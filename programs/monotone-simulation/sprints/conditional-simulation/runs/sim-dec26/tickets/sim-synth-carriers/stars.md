# How much of each forest can one keep?

Use the [model and gap of (1)](demand.md#guarantee). All positive conclusions use an **additional** list hypothesis. The adverse lists below need only the assumed eventual ordinary polynomial HC size. The positive test does not require completeness of any single entry. It preserves a winning proof even if that proof is the only cheap one for its input.

## A simultaneous incidence test

Suppose there are $`L\le N^D`$ upper-sound entries of maximum size $`s\le N^C`$, with sets $`E_j`$ of size $`m_j`$. On every low yes at least one entry has a proof using at most $`t_j`$ negatives on its set. The entries may repeat, may be full DAGs and may share gates. Fix a set of centers $Z$ and nonnegative numbers $`a_{uv}`$ for leaves $`u\notin Z`$ and centers $`v\in Z`$. Require for some fixed $`\delta\gt0`$

```math
\sum_{v\in Z} a_{uv}\le1,\qquad
h_j=\sum_{\substack{u\notin Z,\,v\in Z\\[0pt] \{u,v\}\in E_j}}a_{uv}
 \ge N^\delta\max(1,t_j)
\quad\text{for every }j .
\qquad (6)
```

This test counts a shared edge once at its leaf and credits **every** set containing it. Fix the centers first. Each leaf independently chooses at most one center with the indicated probabilities. The resulting star forest $F$ has $`|E_j\cap F|\ge h_j/2`$ for all $j$ with positive probability. Each count is a sum of independent indicators with mean $`h_j`$, so the failure bound is $`\sum_j\exp(-h_j/8)=o(1)`$. Conversely any forest attaining the indicated quotas supplies a zero-one solution by orienting its stars. Thus at polynomial slack this is an exact criterion for **retaining the absolute budgets by incidence alone**. An actual proof may use fewer requests than its budget.

Keep all the entries with their sets restricted to the intersections. Every original winner still works with support at least $`N^\delta/2`$ and price at most $`2N^{-\delta}`$. For a sparse example, partition the leaves into $b$ equal blocks of size $h$, and have $d$ possible centers for each block, with one entry per pair of block and center. Each set is the indicated star of size $h$. Take $`a_{uv}=1/d`$ on the allowed pairs. The retention is $`h/d`$ in expectation irrespective of $b$, with exact floor attainable by partitioning each block. For $`h=d^2`$, $`b=d^2`$ with common $d$ centers and $`V=d^4+d`$, the list length $`d^3`$ exceeds the size of each support. The test still works for zero price or $`t_j\le\sqrt d`$.

## Worst case for lists of individual star forests

For $`m=\min_j m_j`$, assume each $`E_j`$ is a star forest, with arbitrary overlaps between entries. If $`m\ge1024L\ln(2L)`$, one common forest can retain

```math
|E_j\cap F|\ge m_j/(32L)
\qquad\text{for every }j .
\qquad (7)
```

Orient each component toward its own center, arbitrarily on isolated edges. Reserve as centers all vertices receiving at least $`m_j/(256\ln(2L))`$ edges in some entry $j$. There are at most $`256L\ln(2L)\le m/4`$ such vertices. Discard edges whose original leaf is reserved, losing at most $`m_j/4`$ per entry. Give each unreserved vertex an independent fair center or leaf role.

For a fixed entry expose its original centers first. The number of remaining edges whose head has the center role has mean at least $`3m_j/8`$. The sum of squared ranges of the independent random contributions is at most $`m_j^2/(256\ln(2L))`$. Thus by the bounded-variable lower tail, probability of fewer than $`m_j/4`$ is at most $`(2L)^{-8}`$. The original leaves of these edges are distinct, unreserved and unexposed for this entry. Conditional on passing, fewer than $`m_j/16`$ correctly oriented edges remain with probability at most $`\exp(-m_j/64)`$ by the binomial half-mean tail. Union over entries. Fix a successful split. Each leaf now has at most $L$ distinct eligible heads. Choose one uniformly if possible. The same argument as (6) gives failure probability at most $`\sum_j\exp(-m_j/(128L))`$. These union bounds are less than one at the displayed size threshold. No change of the split with the input is used.

It follows that a sufficient condition, for fixed $`\delta\gt0`$, is

```math
\min_j\frac{m_j}{L\max(1,t_j)}\ge N^\delta .
\qquad (8)
```

This improves [TABLE (23)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/reach.md#few-alternatives-with-arbitrary-sets) from a square root of the support size to the support size when each set individually lies in a star forest. At $`m_j\ge N^\beta`$, $`t_j\le m_j N^{-\gamma}`$ it suffices that $`L\le N^\lambda`$ for fixed $`\lambda\lt\min(\beta,\gamma)`$. A more favorable split in (6) may work well beyond this range.

## Pay the positive conversion

With either test, for large $N$ take support and price exponents both $`\delta/2`$. Apply [TABLE (16)–(22)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md) with old edge length $`r=\binom v2`$ and new order $`V=\lceil r^{8/\delta}\rceil`$. One central low start and one upper false weight at every sufficiently large new order suffice. Up to $`8L(r+1)(s+1)`$ positive gates cover each old weight and reject false inputs through that weight plus $g$. This includes the possible $`1/L`$ loss of selecting a winner. Only that entry's actual circuit is used per draw. Live and reserve negative rails are zero, with no paid guessing of exceptions. No gate for the proof policy is assumed.

Put $`d=1+\lceil\sqrt{\log_2 r}\rceil`$, $`M=\lceil r/d\rceil`$ and $`u=\lceil\log_2 M\rceil`$. Taking the OR per block and charging the [exact selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) gives size at most

```math
r(8L(r+1)(s+1)+1)+2r^2+4(2^u-1)+u+2M+1
\qquad (9)
```

with at most $u$ NOTs for the exact old function, zero on nontriangular lengths. This is one polynomial since $`N=\Theta(r^{16/\delta})`$. The extra exponents must themselves be supplied in terms of the ordinary degree to get a bound in terms of that degree alone.

## An individual proof obstruction at the boundary

Let $L$ centers $C$ have the **same** $m$ leaves $B$, disjoint from $C$, and take $`E_c=\{\{c,b\}:b\in B\}`$. Suppose $`2\le L\le m`$ with $`m+L=o(V)`$. These sets of edges are disjoint but have overlapping vertices. In any common forest a row retaining two edges must have its center as a center of the forest. Every leaf in such a row belongs to it alone among retained rows. Hence the best minimum retention is exactly $`\lfloor m/L\rfloor`$ by partitioning the leaves. The upper bound also follows when this floor is one, since two for every row is impossible.

Under the ordinary premise there are signed answers with absolute budget $`t=\lfloor m/L\rfloor`$ meeting the one-winner test on the **whole cube**. Their OR is exact. In entry $c$ require $`x_e\lor z_e`$ on every edge outside $`E_c`$. Give it two branches.

1. Test HC after deleting all edges at $c$, retaining the same $V$ and $K$.
2. For each leaf $b$ put $`A_b=\bigwedge_{i\in C\setminus\{c\}} x_{ib}`$ and $`Z_b=\bigvee_{i\in C\setminus\{c\}} z_{ib}`$. Require $`Z_b\lor x_{cb}\lor z_{cb}`$. Test HC with the pair on $`cb`$ replaced by $`(A_b\land x_{cb},Z_b\lor z_{cb})`$, the other pairs unchanged.

Both are genuine subgraphs on genuine rails. Ordinary size $`N^A`$ gives a positive paired simulation at twice the ordinary cost per branch by dualizing the logic. The full OR costs $`O(L(N^A+N))`$ since $`mL\le N`$. If some actual clique misses some center, its deletion entry works at zero price. Otherwise take a clique containing all centers. Every modified graph keeps this clique because all its leaves from $B$ have all center links present. If any other center link is absent, the pair at $`cb`$ is forced to genuine low without using $`z_{cb}`$. Thus entry $c$ needs to pay within its row only on leaves for which $`cb`$ is the **unique** missing center link. The sum of these counts over centers is at most $m$, giving the asserted budget.

Now fix any proposed common star forest $F$. Make a clique on $K$ vertices containing $C$ and avoiding $B$. Set every link of $`C\times B`$ high except precisely those in $F$. Keep all outside vertices independent and let them miss the same two clique vertices outside $C$. Fill other cross links to weight $w$. The minimum count is $`\binom K2+O(mL)\lt N/3`$ eventually, and the maximum is $`\binom K2+(V-K)(K-2)-O(mL)\gt2N/3`$. Only the original clique is possible. Every deletion branch fails. At **every** row retaining at least two edges of $F$, each retained edge is a unique missing link, so the second branch requires its negative on **every** proof. Any nonempty further thinning of such a row still has price one. This defeats any sublist of entries with polynomially growing intersections, even with extra negative masks.

This example gives $`L\asymp m/t`$ at the boundary in (8). For a zero budget take a pool of $`m+1`$ vertices and one full star per pool vertex within it. Use the deletion branch or require the entire star high and test HC with that star fixed high. Again demand all outside pairs be defined. Some clique avoids a center or contains the entire pool, so zero cost suffices. No star forest can retain two per row on this pool. For an exact one-winner obstruction see the next test.

## Stars at every vertex and a unique winner

Take all $V$ full stars, or any polynomially growing substar per center, even with each edge in at most two sets. For example on a cycle use the next $`\lfloor V^{1/3}\rfloor`$ neighbors per vertex, giving disjoint sets of edges. The deletion branches alone accept on at least $`V-K`$ indices on every true word, at zero own price, and their OR is exact. Within a single forest the best possible minimum for full stars is one, by a spanning star and the existence of a leaf.

For the unique-winner variant, use the full stars. At weight $w$ enable just the first successful deletion, giving priority to isolated vertices. Compute the selector **positively on that layer** by simulating all ordinary deletion tests and the priority rule with De Morgan duals, using $`[|Y\setminus\{e\}|\ge w]`$ for each input complement. The selector never uses negative rails. The deletion branch still enforces upper soundness on its own. One polynomial cost bound for separate copies of all selectors and branches is $`O(V(V(N^A+N^2)+N^3))`$ including thresholds and priority comparisons. For every vertex there is a low yes with just that vertex isolated. Fix a $K$-clique elsewhere and join the remaining nonisolated vertices each to a clique vertex, then fill arbitrarily away from the isolated vertex to weight $w$. A leaf or isolated vertex of any proposed forest can therefore be the **sole** winner. Its retained support has size at most one. The same selector among just the pool entries above gives a sole winner also at list length $`m+1`$, by isolating a forest leaf in the pool. These tagged variants use only the promised completeness and upper soundness.

## Even paying separately for many placements can fail

Consider the two-branch rectangular example, the zero-price pool or the untagged deletion list. Allow every paid copy its own relabelling, coherent substitution of constants or raw old positive bits at input rails, and suppression of negative labels. No pair may have both rails simultaneously high on any old input. This includes the live pair $`(x_i,0)`$ and reserve $`(0,0)`$ in TABLE's draws. Require the final OR of copies to be correct on the old band. No separate per-copy embedding assumption is necessary.

Each resulting output is constant false or **one conjunction** of old raw bits, possibly empty. Indeed each pair has at most one rail that can ever rise, by testing the all-ones input. The outside guard requires all surviving outside signals high. Conditional on this conjunction every outside pair is fixed. The deletion answer is then constant. For the rectangular second branch, $`Z_b`$ is now fixed. If high, the modified pair is constant low. Otherwise the required pair must be defined and therefore is fixed on success, imposing at most one more raw bit. The terminal test is then constant. The pool's all-high branch similarly appends a conjunction. If deletion succeeds its outside conjunction already suffices. Arbitrary fan-out, repeated labels and independently purchased masks do not alter this argument.

At old clique size $`k=\lceil v/2\rceil\ge3`$, correctness just on weight $`\binom k2`$ forces each accepting conjunction to contain all edges of the accepted clique. Otherwise exchange a missed edge for an outside edge. The result is false because two different minimum cliques differ by at least $`k-1`$ edges in each direction. Thus at least $`\binom vk`$ distinct output gates of copies are needed even allowing sharing. This defeats the OR of placements before any likelihood calculation. It permits changing all copy wirings but does not cover new internal logic, arbitrary positive preprocessing or the extra selector of the tagged example.

## Checks

[Stars.lean](Stars.lean) proves the disjoint-row averaging, forced requests given the star incidence property and the one-conjunction bound given false extensions. Lean 4.19.0 with the [same pinned Mathlib and replay convention](demand.md#checks) reported only `propext`, `Classical.choice` and `Quot.sound`. [stars.py](stars.py) checked 70,208 rectangular patterns, 1,930 common forests, four exact extrema, 6,561 paired projections on toy terminal circuits and 42,746 pairs of minimum cliques. Run `python3 -B stars.py` and substitute `Stars.lean` in the linked command. The conversions, probabilistic bounds and full circuit lower bound are hand arguments.
