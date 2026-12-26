# CHECK of invariant ranks for native HALF-CLIQUE

**Confirmed.** The native family implication in [lift.md](https://github.com/amcnamara/research-complexity/blob/0b321964a0b430080490a05f8013e5ac648bbc9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/lift.md) holds at the same capacity schedule. The hypothesis at **all sufficiently large orders** supplies the ordinary circuits used at larger orders. No further circuit hypothesis is needed. This checks the implication only. It supplies neither its antecedent nor a new lower bound.

Write $`N=\binom v2`$, $`F=F_v`$ for clique threshold $`\lceil v/2\rceil`$ on the whole edge cube and $`K=K(v)\ge1`$. Suppose one rank $`0\le R\lt K`$ gives the cuts $`C_i=[2R+F\ge i]`$ for $`1\le i\le 2K-1`$ at joint cost $`B(v)`$, where $K$ and $B$ each have a fixed polynomial bound in $N$. The conclusion provides one vertex-invariant rank $`0\le S\lt K`$ with every cut of $`2S+F`$ together at a fixed polynomial cost. Count each binary AND and OR once, at unrestricted depth with sharing, free wires, fan-out and constants, and zero NOTs in the final circuit. The choice is nonuniform. No action on the gates or preservation of the old rank values is required.

## Exposure and the frozen test

The [review record](../../results/lb-check-redesign.json) carries the frozen test, exposure and hashes of the three files at `0b321964a0b430080490a05f8013e5ac648bbc9e`. I previously checked the partition, native and large-block bounds, width, orbit score decoding, matching, odd cuts, density and arity in this sprint. In particular I knew the distinction between reading supplied scores and designing new cuts. Before seeing this proof I recorded an independent construction using the maximum of a sum of sampled ranks, and checked a local Lean lemma for the repair of its boundary. The pin instead selects a representative and takes an order statistic.

**Adverse case.** For even $`v\ge4`$ consider the orbit of a clique on $`v/2`$ vertices with the rest isolated. There are $`b=\binom{v}{v/2}`$ labelings. Let $Q$ test that a designated half avoiding vertex one is a clique. Its probability is $`1/b`$ on this orbit. For $`Q'=Q\lor[\deg(1)\gt0]`$ the probability is $`1/2+1/b`$. Any list of $m$ permutations preserving the strict majority answer for every labeling must satisfy

```math
m(1/2+1/b)\ge\lfloor m/2\rfloor+1,\qquad m\ge b/2.
```

Indeed each permutation bijects the orbit, so averaging the counts over its members gives the left side. For an OR of observations of $Q$ one similarly needs at least $b$ copies. Sampling alone can therefore miss the exact target by one vote.

These can even be cuts of a cheap native rank **under the family hypothesis**. The following control uses capacity $`N+2`$ solely for this test. Extract an ordinary circuit for $F$ as below. Let $`D_j`$ return zero below weight $j$, $F$ at weight $j$ and one above. On that layer use the omitted-bit thresholds below to supply complements and mask the other layers by weight tests. Take $`D_{-1}=1`$ and $`D_{N+1}=0`$. For $`R_0=|x|+Q'`$, the even and odd cuts at $`2j`$ and $`2j+1`$ are

```math
[|x|\ge j]\lor(Q'\land[|x|\ge j-1]),\qquad
D_j\lor(Q'\land D_{j-1}).
```

The same holds with $Q$. At orbit weight $w$ the cut at $`2w+2`$ gives the indicated test. This obstruction concerns two particular aggregation rules. The redesigned rank below need not agree with either rule.

## Audit of the pinned route

**Ordinary computation at a different order.** Adjoin the constant $`C_{2K}=0`$. Then

```math
F=\bigvee_{j=0}^{K-1}(C_{2j+1}\land\neg C_{2j+2}).
```

Exactly the last true address matters, with no term true when the score is zero. This costs at most $`B(v)+3K`$ ordinary gates. In particular the premise provides ordinary size $`Z\le B(V)+3K(V)`$ at order $`V=4N`$, where $`\binom V2\lt8N^2`$. No monotonicity or relation between the schedules at these two orders is used.

**Representative.** For prescribed initial adjacency bits use the association graph of pairs of positions and original vertices. Distinct pairs can be adjacent only when both coordinates differ. For each prescribed position pair also require equality of the corresponding original edge and the prescribed bit. A clique of size $v$ gives a bijection meeting exactly those constraints, and every feasible bijection yields such a clique. There are $`v^2`$ old vertices. Joining $`v^2-2v`$ universal vertices makes the native threshold $`v^2-v`$. Reaching it forces one old vertex from each position class and every universal vertex. The padding works already at $`v=2`$.

Try zero after each feasible prefix. Its feasibility answer complemented gives the next bit of the lexicographic minimum. The induction starts at the empty prefix and ends at a graph in the orbit. Equal orbits therefore give identical representatives $`c(x)`$. At most five ordinary gates implement each equality, there are fewer than $`v^4`$ relevant pairs per step, and the output needs one further complement. Hence $`A\le N(Z+5v^4+1)`$ for the entire map, with its earlier outputs shared.

**Sampling and the common cut level.** With the pin's $`t=2K-1`$, $`a=N+1`$, $`b=N+\lceil\log_2(t+1)\rceil+1`$, $`D=32ab`$, $`m=16aD`$, the two tails of [Hoeffding's inequality, Theorem 2.2](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2) cost at most $`2^{N+1}t\exp(-4b)\lt1`$ after a union bound. One fixed list suffices for every input and address. The raw count $`U_i(x)`$ and representative count $`V_i(x)=U_i(c(x))`$ differ by at most $`2D`$ since their means coincide. For every weight $w$, $`h_w=10aD-4Dw`$ lies in $`[1,m]`$. At a fixed input the cuts $`[V_i(x)\ge h_{|x|}]`$ are exactly the cuts of the score in that position in descending order. All sampled scores have parity $F$ and lie in the original range. This gives a single invariant rank including at ties and when $`K=1`$.

**Exactness outside a layer.** At weight $w$, the bit $`[|x|-x_j\ge w]`$ equals $`\neg x_j`$. A gate and its De Morgan dual cost at most two positive gates, and a complement exchanges wires. Thus the layer computation $`Q_{i,w}`$ is exact at that weight. With actual weight $k$, formula (4) omits all $`w\gt k`$. The true layer witnesses every required one by the count bound. If a smaller layer accepts, its raw guard forces

```math
V_i(x)\ge U_i(x)-2D\ge h_w-4D=h_{w+1}\ge h_k.
```

This implication tolerates arbitrary wrong values of the representative off its layer. The strict layer change pays for **both** count discrepancies.

**Joint size.** A prefix count table uses at most two gates per length and threshold. The full weight and all omitted-bit counts cost at most $`2(N+1)N^2`$. The raw table and one table per layer together cost at most $`(N+2)(mB(v)+2tm^2)`$. Add $`2(N+1)A`$ for the representative copies and $`3t(N+1)`$ for combining terms. This verifies (1) under the joint accounting. Every term is bounded by a fixed polynomial in $N$.

## Independent proof by rounding a maximum

Here is a second construction for precisely the native family implication. It uses neither lexicographic choice nor a majority decision near an orbit median.

Set $`e=8(N+1)^2 K^2`$ and $`T=(N+1)e`$. Fix a list of $T$ vertex permutations such that every sum $`\sum_j R(\pi_j x)`$ differs from its uniform expectation by at most $`e/2`$. For independent samples with summands in $`[0,K]`$, the probability of any failure is at most

```math
2^{N+1}\exp\left(-\frac{e^2}{2TK^2}\right)
=2^{N+1}\exp(-4(N+1))\lt1 .
```

Compute the two raw integer scores $`A_b`$ for $`b\in\{0,1\}`$, and define the invariant maximum $M$ and rank $S$ by

```math
A_b(x)=e|x|+\sum_{j=1}^T (R(\pi_j x)+bF(x)),\qquad
M(x)=\max_{\sigma} A_0(\sigma x),\qquad
S(x)=\lfloor M(x)/T\rfloor .
```

The maximum is invariant by reindexing and $`M\le T(K-1)+eN\lt TK`$. The two summands per copy for the two choices of $b$ are available in unary. The number of true even cuts is $R$, and the number of true odd cuts is $`R+F`$. Each score increases by at least $e$ when any one zero becomes one. The common expectation of the rank sum within each orbit implies

```math
A_b(x)\le M_b(x):=\max_\sigma A_b(\sigma x)=M(x)+bTF(x)\le A_b(x)+e .
```

The even cut at $`2j`$ is $`[M_0\ge jT]`$ and the odd cut at $`2j+1`$ is $`[M_1\ge(j+1)T]`$. Both use the same rounding of the same maximum. The maximum in this definition must still be implemented cheaply.

### An ordinary comparison

For a needed threshold $u$, let $`H=[M_b\ge u]`$. A polynomial-size Boolean verifier with auxiliary bits checks that a square array is a permutation matrix and that the corresponding relabeling makes $`A_b\ge u`$. Testing one entry per row and column and selecting each relabeled edge by the indicated pair of entries costs $`O(v^4)`$ ordinary gates. The threshold computation counts at most $`L=TK+eN`$ bits, including copies of each edge. With the source circuits a bound on verifier size is $`O(P)`$ for

```math
P=N+v^4+TB(v)+L^2 .
```

To see the exact ordinary circuit cost, introduce one variable per gate and impose its truth table by clauses of length at most three, one for each forbidden input/output tuple. Force the output to one and pin the $N$ input variables by unit clauses whose signs depend on the actual input. Repeat literals to fill shorter clauses. Pad by tautologies to a common count $`p=O(P)`$ with $`p\ge N`$.

Use [Karp's clause construction, p. 97](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf#page=17). Take three occurrences per clause, connecting two from different clauses precisely when they are consistent. A clique of size $p$ selects simultaneously satisfiable literals, one per clause, and the converse follows by choosing one true occurrence per clause. Join $p$ universal vertices. Order $`4p`$ has threshold $`2p`$, exactly requiring that old clique. The only variable signs come from the pinned units, so all adjacency tests together have ordinary cost $`O(p^2)`$. The family hypothesis supplies the ordinary answer at cost $`B(4p)+O(K(4p))`$. This is fixed-polynomial in $N$ because $p$ is polynomial and tends to infinity. This proof uses the larger family member to price a Boolean function of the original inputs, with no free existential gate.

### Positive comparison on the boundary

Write $`A=A_b(x)`$ and $`A^{(i)}=A_b(x^{i\gets0})`$. Compute $`z_i=[A^{(i)}+e\ge u]`$. Let $`H^\pm(x,z)`$ be the ordinary circuit turned into a positive one by supplying the two polarities of each input and propagating both polarities of gates. Return

```math
[A\ge u]\ \lor\ \bigl([A+e\ge u]\land H^\pm(x,z)\bigr).
```

The first test suffices above the boundary and the second rejects below it. In the remaining window $`A\lt u\le A+e`$, a zero bit leaves $A$ unchanged and hence $`z_i=1`$. A one bit drops the score by at least $e$, so $`A^{(i)}+e\le A\lt u`$ and $`z_i=0`$. This proves exactness at equality as well. The construction makes no assumption on $`H^\pm`$ for inconsistent literals. With an extra copy per omitted bit, two polarities per ordinary gate and separate copies even across cuts, the total positive cost is at most

```math
O\!\left((2K-1)\bigl((N+1)P+p^2+B(4p)+K(4p)\bigr)\right).
```

All occurrences of $K$ without an argument in this proof are the original $`K(v)`$. The larger-order capacities affect the price only.

## Verification coverage

* From `lean/` run `LEAN_PATH='' lean --trust=0 -DwarningAsError=true` on [Repair.lean](Repair.lean). In Lean 4.19.0, `RankRepair.recover` verifies the exact boundary patch assuming the bracket, deletion bounds and ordinary answer on consistent literals. `fits` verifies the integer capacity, `both` the cut identities, and `reindex` invariance of a maximum under surjective reindexing. The first two use `propext` and `Quot.sound`, the third also uses `Classical.choice`, and the fourth uses no axioms.
* Run `python3 -B orbits.py` in this directory. [The finite tests](orbits.py) build 8,254 padded prefix graphs over all orders two through four, all labeled inputs and all prefixes, including 5,842 infeasible ones. They check actual edges for candidate cliques, allowing repeated second coordinates. On orders four and five they test each redesign at capacities one, three and the vertex count. Each passed 16,192 native cut checks, including monotonicity, invariance and parity. Removing the pinned guard caused 1,913 errors. The maximum construction encountered 1,314 boundary cases, including 122 where the raw comparison missed a one. The script also tests the rare-orbit calculation through order fourteen. The finite lists were deliberately biased to test the deterministic steps. The tests of the maximum use exhaustive small orbits as the correct ordinary answer and allow either value for inconsistent literals.
* I replayed `Lift.lean` and `lift.py` directly from the pin. The five declarations passed with subsets of `propext`, `Classical.choice` and `Quot.sound`. They cover the guard, endpoints and rank extraction. The script passed 32,410 guard cases, 10,650 prefix decisions, four unshifted failure controls and 448 triangle-control comparisons. The two sampling arguments, graph reductions, gate counts and complete implication are hand proofs.

## Related work and limits

The ordinary-to-positive layer step is the observation attributed to Berkowitz in [Karakostas, Kinne and van Melkebeek, pp. 5–6](https://pages.cs.wisc.edu/~dieter/Papers/r-monotone.pdf#page=5). [Pelillo, Theorem 2.1](https://proceedings.neurips.cc/paper_files/paper/1998/file/0f3d014eead934bbdbacb62a01dc4831-Paper.pdf#page=2) gives the full association-graph comparison. The prefix variant follows by dropping unprescribed requirements. [Anderson and Dawar, introduction](https://arxiv.org/pdf/1401.1125#page=2) distinguish invariant functions from circuits whose gates realize all symmetries. [The earlier orbit-law comparison](https://github.com/amcnamara/research-complexity/blob/0b321964a0b430080490a05f8013e5ac648bbc9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/result.md) restricts the rank rule's observations. Here the graph itself determines the representative or enters the maximum comparison. The earlier comparison is background only.

On 26 December 2026 I checked program and public search, primary statements and both citation directions for the association-graph and symmetric-circuit records, including the latter's [journal identifier](https://doi.org/10.1007/s00224-016-9692-2) and preprint. The S2AG CS v2 snapshot is dated 10 November 2026 with citing works since 2020, Crossref links through July and arXiv metadata through 25 December. Some public shards used lexical fallback and reference lists were incomplete. Priority is open.

The invariant replacement is justified for the prescribed family. A promise at one length alone would leave the use of a larger-order ordinary circuit unaccounted for. No later extension, other target or negation budget is covered by this verdict.
