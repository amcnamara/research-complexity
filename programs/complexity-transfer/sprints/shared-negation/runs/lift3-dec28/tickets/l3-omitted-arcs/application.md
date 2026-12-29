# The cost of omitting direct dependencies at the WINDOW endpoint

**Candidate · circuit.** Keep the [fixed graph, charge, both closures and gate costs](selector.md#the-fixed-decision). Use $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and physical price $`P^a`$ at fixed $a$. Say a circuit qualifies at $r$ if in some allowed topological order there are $r$ forward pairs with distinct endpoints and no corresponding direct positive paths from the earlier NOT output to the later NOT input. Every positive path of length zero between those ports counts. Shared producers, arbitrary depth, arbitrary bypasses and complete redesign under this condition are allowed. Write $`K_{a,r}^{\rm miss}(P)`$ for the least number of NOTs among qualifying full decisions.

For every fixed $`a\gt5`$ and $`0\le r=O(\ell)`$ on all sufficiently large orders, under the original three lower premises,

```math
      K_{a,r}^{\rm miss}(P)=
          \max\{2r,\ \ell-L+\tfrac32\log_2(1+r)\}+O_a(1).             \qquad (12)
```

In particular the statement holds at the literal cap $`P^8`$. The lower inequality holds for every fixed $`a\gt0`$, without the restriction $`r=O(\ell)`$, and even for a matching of pairs **unwitnessed on the chosen chain**. The upper inequality uses the reviewed constructions with no lower premises. Constant factors in a fixed bound on $`r/\ell`$ can change the starting order. The additive error can be taken independent of the growth rate of $r$.

## One product and one actual word

Retain induced packing, fixed-alphabet Index lifting at $`2^{32784}`$, and connected rational Tseitin degree as in [the lower comparison](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). Keep $`Z=\{F_-=0,F_+=1\}`$ for the [reviewed pair](../l3-review-projections/review.md) and $`X=U\cap Z,Y=V\cap Z`$. Use [the hour-seven placement](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` on the [common core path](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) at `570dc500ef509dfb9874f879449eeaba8e9ff428`.

Specifically choose price $`B=P^{\max(8,a)}`$, a fixed linear interior weight interval, and task order $`\lceil H\log_2 B\rceil`$ with $H$ sufficiently large. This gives $`m=\Theta_a(P/\ell)`$ fresh disjoint tasks, each of positive price strictly above $B$. This is the **only** hardness input to the proof. Use one substitution by constants and positive wires and one fixed padding. All successes together give a point of $X$, and one failure with the others successful gives a point of $Y$. Each task has a successful top. The long stem and the other pins stay fixed throughout. There is no new hardness hypothesis for a narrow band.

Take one physical decision and any one permitted order of its $k$ NOT inputs, word $p$ high bit first. Use the [minimum rule](../l3-packed-drops/packing.md#minimum-rule). Starting at top vary one fresh task and retain the success minimizing the word, keeping the previous retained inputs and the untouched tops. If the minimum success $l$ and maximum failure $h$ had $`h\le l`$, the [guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches) for guess $l$ would solve the task within $B$. Clamp the complements, fold the clamped output backwards through their actual clamped producers with OR for a guessed zero and AND for a guessed one. The first disagreement controls the result. On agreement it is the original decision. Each NOT funds one fold gate, and all original shared positive gates need only one copy. This contradicts the task price even with input complements paid at the physical cap.

It follows that $`l\lt h`$ and each $(l,h]$ is hard at $`P^8`$ on the **original** tails $`X_{p\ge l},Y_{p\le h}`$. Indeed a cheaper positive separator pulls back by wires and constants. The previous positive word dominates $h$, by raw ordering, so the saved success strictly decreases the word. All $m$ intervals are disjoint. Reversing these positive steps gives an increasing raw chain with $m+1$ distinct actual words. This proof does not first assume extra disjoint intervals and does not pool witnesses from different implementations.

## Counting what the chain must witness

Apply [the square count (9)](squares.md) to these words. Every missing pair is unwitnessed by the positive path test. More generally take *any* matching of unwitnessed pairs in this order on this chain. Hence

```math
            2^k\ge C^{-1}(1+r)^{3/2}(m+1).
```

In the [score convention](../../../../CONTROL.md), take depth $j=k$, unit weights on the selected complete words and zero elsewhere. The selected average is $`\alpha=1`$, the uniform mean $`W=(m+1)/2^k\le C/(1+r)^{3/2}`$, and conditioning costs zero. The new fact is the independent upper bound on $W$ uniform over **all** lists with these missing witnesses. Without it this postselection would be tautological. The basic interval count remains $m$. It is the density of actual words that improves.

Also $`k\ge2r`$ by disjointness. These are the two lower terms of (12). For the converse take [the physical circuit (6)–(8)](selector.md) with one fixed order, all first endpoints before all second endpoints, and $`D=1+\lfloor P/g\rfloor`$. For eight take $`g=\lfloor\ell/128\rfloor`$, and for the other degrees use the stated fixed coefficient with $`37g\lt(a-5)\ell`$ by a linear margin. Then $`\log_2D=\ell-L+O_a(1)`$. The circuitry producing exactly one flag and the full positive receiver fits the actual cap. This proves the upper inequality. The unmodified reviewed binary selector uses all binary words of length $k$ up to its final rank. For each position $i$ the two ranks $`2^{k-i}-1`$ and $`2^{k-i}`$ occur on the full raw chain since $`2^{k-1}\lt D`$. Their sole gain is at $i$ and every later position drops. Thus **every** forward pair is witnessed there. Its unrestricted upper remains intact.

## Scales and the structural class

For any fixed $`0\lt\theta\lt1`$ and $`r=\Theta(\ell^\theta)`$ the answer in (12) is $`\ell-(1-3\theta/2)L+O_a(1)`$.

* At $`r=\Theta(\ell^{1/3})`$ this gives the lower midpoint $`\ell-L/2-O_a(1)`$, with the matching upper on that class.
* At $`r=\Theta(\ell^{2/3})`$ the price is $`\ell+O_a(1)`$. At $`r=\Theta(\ell)`$ with $`2r\le\ell`$ it is $`\ell+L/2+O_a(1)`$. If $2r$ dominates, use the maximum in (12).
* Every slower diverging $r$ in the nontrivial range still adds $`\tfrac32\log_2(1+r)-O_a(1)`$ bits. In particular $`r=\Theta(L)`$ adds $`\tfrac32\log_2 L-O_a(1)`$. No exponent of $P$ depends on the desired gain. The conclusions restrict to any subsequence on which the corresponding hypotheses hold.

In reverse, at $`k\le\ell-L+s`$ every matching of unwitnessed pairs on the chain has size $`O_a(2^{2s/3})`$. The endpoints of a maximal matching meet every unwitnessed pair. Deleting at most twice that many positions therefore leaves a complete forward set of **witnessed** direct dependencies. At constant overhead the loss is bounded independently of $P$. This statement applies to each allowed order using its own actual chain. It requires no common set of positions selected in advance across redesigns.

## More detailed restrictions

Place prescribed paired positions in their specified relative order, permitting extra unpaired positions. Let $K$ denote the restricted minimum as above, requiring those missing arcs. Apply [the placement estimates](placements.md) to the same chain. Conversely, for a constructed fraction $`2^{-\lambda}`$ use at most $`\max\{2r,\lceil\log_2D+\lambda\rceil\}`$ positions in (6). The fractions there persist on adding free positions. The same fixed costs give the following consequences at eight and every fixed $`a\gt5`$, still for $`r=O(\ell)`$.

* With separated intervals the price is $`\max\{2r,\ell-L+r\log_2(4/3)\}+O_a(1)`$. Thus already $`r=\Theta(L)`$ yields a term of order $L$.
* With uniformly matched designated positions, for fixed positive absolute constants $c,C'$ and probability tending to one as $`r\to\infty`$, the price lies between $`\max\{2r,\ell-L+c\sqrt r\}-O_a(1)`$ and $`\max\{2r,\ell-L+C'\sqrt r\}+O_a(1)`$. Here $`r=\Theta(L^2)`$ gives a term of order $L$. The event is about the given relative order, before circuit choice, with no randomness at evaluation.
* At worst among placements with $w$ disjoint intervals in a largest such subset, insert (11) in the second term of (12) in place of the logarithmic penalty, with additive $`O_a(w+1)`$. When $r/w$ is bounded the penalty is $`\Theta(w)`$ before the maximum with $2r$.

All lower conclusions use the three stated inputs. None asserts a larger unrestricted lower bound. In particular omitting direct connections is an additional structural requirement, and the reviewed unrestricted endpoint precludes requiring a growing matching of such omissions from every cheap circuit.
