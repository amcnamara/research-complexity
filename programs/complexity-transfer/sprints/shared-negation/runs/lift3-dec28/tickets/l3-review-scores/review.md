# Short scores on the ordered rank selector

**Confirmed for the stated minimizing sequence.** At every sufficiently large order of the fixed ordered split family, there is one deterministic nonuniform separator of actual physical size $`s=O(P^6)\le P^8`$ with $`k\le\lceil\ell\rceil-16`$ NOTs, where $P=16v$ and $`\ell=\log_2 P`$. For every eligible substitution, every order and tie resolution, every $`0\le j\le k`$ and every nonnegative score on the first $j$ actual NOT inputs with uniform word mean $W\gt0$ and sequence mean $`\alpha`$, it satisfies

```math
 \frac{\alpha(m+1)}{W}
 \le 2^j\left(1+\left\lfloor\frac{2^{k-j}-1}{h}\right\rfloor\right),
 \qquad d=\lfloor\ell/2\rfloor,\qquad h=\lfloor(d+1)/4\rfloor .
```

The quantifier on the circuit matters. This example blocks a universal improvement for short scores on these minima. It leaves open the case of circuits promised to save a growing number of NOTs.

**Review boundary.** The [supervisor's review order](https://github.com/amcnamara/research-complexity/blob/0ebdf248c14eca18bab1cefa94935b734a6037f2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-233129-startup.md) identifies `l3-prefix` at `77502b1a38b160fc759a7eb50fb447cf271af927`. I checked [prefix.md](https://github.com/amcnamara/research-complexity/blob/77502b1a38b160fc759a7eb50fb447cf271af927/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix/prefix.md) and [check.py](https://github.com/amcnamara/research-complexity/blob/77502b1a38b160fc759a7eb50fb447cf271af927/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix/check.py) by Git object and matched both hashes. Later files and sibling claims are outside this verdict. I previously reviewed a different two-output construction, knew the brief and earlier bounds, and had seen public commit titles about scores and the selector. I froze exposure and an indicator-bin test before opening this proof. The principal adverse case was a block whose changes are hidden by constants, repetitions or an already restricted top.

## Fix one circuit before the product

I used the [32-cycle construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) and [rank recursion](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) at the brief revision. Keep all labels, constants, split trees, requests, matching and the first-core-vertex charge fixed.

1. **Incidences.** Each owner absorbs the runs wholly matched to it. Each owner has bounded degree and a bounded number of requests, and any residual run has bounded length and hosts at most one filler per position. There are at most two partial runs per owner. With $n$ owners, $M$ original links, $J=1000\Delta$, alphabet $q$, and $t$ core cycles, the incidence bound is $`D\le 2Mq+128n(J+3)+\Delta t+6\lfloor t/32\rfloor+40`$. The first terms count the split links and the partial runs. At most one isolate straddles each run boundary, losing at most three edges. Four filler edges and their requests cost at most forty incidences. The first two terms total at most $v/100000$ by the fixed alphabet and owner bound. Core vertices number at most $4v/5$ by the matching, with at least $1000\Delta$ vertices per cycle. Thus $`D\le0.00086v+40\le0.0009v`$ eventually. Connectivity makes the quotient connected, so with maximum group size $G$, $`D\ge2(v/G-1)=\Omega(P)`$.
2. **Both closures.** For group $b$ list the boundary strings with an internal completion using present tuples, and take their binary affine hull $`A_b`$. Write $r$ for the sum of local dimensions, counting empty lists as zero. Let $S$ contain the common crossing assignments whose restrictions lie in all hulls, with any empty list forcing $`S=\varnothing`$. A coherent global assignment remains a witness under additions. Under deletions from a negative column, every listed string still satisfies the sum of the group's parity equations. Each two-entry table is affine in its address bit, so this holds throughout the hull. Summing over groups cancels both copies of each crossing term after internal cancellation, contradicting odd charge. Thus deciding nonemptiness of $S$ suffices.
3. **Physical gates.** The reviewed [interval implementation](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) uses local monotone list tests and signed consistency of the containing hyperplanes. At start $a$ and width $w$, reject empty lists or ranks below $a$, accept live ranks at least $a+w$, and decide consistency in between. For each complement of a test for a list point outside a hyperplane, use one shared child restricting that list to the hyperplane at unchanged start and width $w-1$. A true complement on a consistent input preserves the lists. A false complement on an inconsistent input empties a list or lowers rank and preserves inconsistency. These directions suffice for the monotone circuit in both signs. Width zero uses only the guards. Each positive width costs $`O(P^3)`$ besides $O(P)$ children, from inserting linearly many linear-length rows at linearly many pivot positions with both signs. Width zero costs $`O(P^2)`$. Thus width four costs $`O(P^6)`$ with the original selector flags shared at every call.
4. **Actual transcript.** Take $`B=\lfloor D/4\rfloor+1`$ and $`k=\lceil\log_2 B\rceil`$. The incidence bound gives $`B\le P/2^{16}`$ eventually. Pad on the right. At each depth OR the active flags ANDed with their rank split tests. Only one flag is active, so this aggregate gives the next digit of $`p=\lfloor r/4\rfloor`$. Negate it once and wire both branches. Each next aggregate depends through left flags on the preceding NOT, fixing their order. All remaining operations use binary AND and OR. Count every physical gate once, including input complements and shared producers. Wires, inputs, constants, depth and fan-out are free.

### Why the actual size suffices

The size upper bound alone would leave a gap. In the specified triangular table let $T(i,t)$ test whether the first $i$ unary dimension bits contain at least $t$ ones. Build a separate OR gate for each interior cell using $T(i-1,t)$ and the conjunction of bit $i$ with $T(i-1,t-1)$. The left child's split uses $T(D,Q)$ with

```math
 Q=4\cdot 2^{k-2}=2^k,\qquad 2Q\le D\lt4Q .
```

This follows from $`2^{k-1}\lt B\le 2^k`$ once $D\ge8$. For each $0\le a,b\lt Q$, follow $a$ first predecessors and $b$ second predecessors. The resulting cell $(D-a-b,Q-b)$ is interior since $Q-b\ge1$ and $D-Q-a\ge1$. These pairs identify $a,b$ uniquely. Thus $`s\ge Q^2=\Omega(P^2)`$ from actual gates in the cone, with no charge for unused padding. This count is specific to that implementation.

## Try to hide a hard block

Fix any eligible common substitution and any step. Fix earlier positives and later tops. The fresh top gives a positive host word $z$, possibly with many zeros. Positive wiring gives $x\le z$ for every image $x$ of this block. For a positive, all hulls are nonempty, $`A_b(x)\subseteq A_b(z)`$ and $`\varnothing\ne S(x)\subseteq S(z)`$. For every designated negative the single-negative promise forces an empty solution set. No assumptions on multiple negatives enter.

Suppose every positive loses at most $d$ rank from $z$. At most $d$ local hulls change. Since the groups are bounded, there are at most $`(1+CP)^d`$ configurations, encoding changed groups and new hulls with padding, for a fixed constant $C$. This bound ignores the number of logical inputs. For fixed $y$, the test $`y\in S(x)`$ is monotone of size $O(P)$. Enumerate internal assignments for each list entry, then OR over subsets of entries whose hull contains the required string, ANDing the entries within each subset. Conjoin across groups. Repetition of wires costs nothing.

**Density check.** Translate by a point of $S(x)$. Map the direction space of $S(z)$ by the local restriction maps into the product of the larger local direction spaces modulo their smaller ones. The kernel is the direction space of $S(x)$. The target has dimension $r(z)-r(x)$, so the image has at most $`2^d`$ points even if several constraints coincide. This proves the pinned density estimate without assuming a full top or independent changes. The pin's independent draws from $S(z)$ therefore miss some configuration with probability at most

```math
 (1+CP)^d 2^{-N/2^d}\le 1/2,\qquad
 N=2^d\left(1+\left\lceil d\log_2(1+CP)\right\rceil\right).
```

**Independent deterministic check.** Write $S(z)=y_0+V$. For each configuration record the nonzero linear forms on $V$ vanishing on the direction space of $S(x)$. There are fewer than $`2^d`$ per configuration by the kernel argument. Count incidences with multiplicity across configurations. A direction can detect at least half the remaining incidences by taking the value one, since each nonzero form has equally many zeros and ones. Choose such a direction and discard the detected incidences. After $d+1$ choices at most half the original number of configurations still have any undetected form.

For every resolved configuration, the span of these directions maps onto the quotient of $V$ by the direction space of $S(x)$. A proper image would admit a nonzero annihilating form, contradicting detection. Thus translating this span by $y_0$ hits $S(x)$, whatever its offset. Repeat on unresolved configurations with all their forms restored. Fewer than $`2^L`$ configurations need at most $L$ batches, each contributing at most $`2^{d+1}`$ points. Taking $`L=1+\lceil d\log_2(1+CP)\rceil`$ matches the required order of cost.

Either way, hardwire the resulting points and OR their membership tests on the block. The same list accepts all positives and rejects all negatives. The list may depend on this step's exterior constants. It is used solely to contradict hardness. Its cost including the OR is $`O(P^{3/2}\ell^2)=o(P^2)`$, eventually at most the actual $s$ uniformly over substitutions. This contradicts the active block hypothesis even when port changes are concentrated on few logical variables.

## From a witness to every tie

Some positive therefore loses at least $d+1$ rank. Every minimizer has word at most $`\lfloor(r(z)-d-1)/4\rfloor`$, hence loses at least $h$ in word value. A saved minimizer need not lose $d+1$ in raw rank. With $d=6$ and old rank seven, a witness of rank zero ties a choice of rank three. Both give the required word decrease of one. Restart from the saved positive itself, which is exactly the next top image. This induction applies to any order and all ties without changing the map.

For $j$ bits, a prefix occupies an integer interval of diameter $`2^{k-j}-1`$. If it has $n$ visits then $`(n-1)h\le2^{k-j}-1`$. This includes the initial visit and uses $h\ge1$ eventually. For score values $g_u$ and prefix counts $n_u$, the target ratio is

```math
 2^j\frac{\sum_u n_u g_u}{\sum_u g_u}.
```

The denominator is positive. The weighted mean is at most the largest count, attained by the indicator of a busiest prefix. This proves the claim even for scores chosen after the sequence. At $j=0$ this counts all $m+1$ visits. At $j=k$ each word occurs at most once. An empty product gives just the initial visit.

## Checks and attribution

- [Cone.lean](Cone.lean) proves the split bounds and the count given closure under both table predecessors. [Batches.lean](Batches.lean) proves the finite simultaneous detection statement under the per-form balance and cardinality assumptions. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero. `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`. The geometry, wiring, asymptotics and final score calculation are hand arguments.
- [stress.py](stress.py) checks all maps from eight list bits to constants or two raw wires in a model with two groups sharing two boundary bits. Of 63,135 positive-top cases, 56,574 contain constant zeros, 58,192 repeat wires and 27,414 have a proper affine top. These counts overlap. The test verified 315,675 covers. Separately, active-flag evaluation checked 5,115 rank inputs. Longest paths allowing all next ranks up to the last tied rank met the bound in 7,365 cases, with 6,682 tight. The pinned test reproduced 12,297 live inclusions, 2,657 cover checks, 328,747 list-depth pairs and 6,112 roundings. These small models assume no hard block and do not establish the host asymptotics.

```sh
R=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28
D=$R/tickets/l3-review-scores
git show "77502b1a38b160fc759a7eb50fb447cf271af927:$R/tickets/l3-prefix/check.py" | python3 -B -
python3 -B "$D/stress.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Batches.lean")
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Cone.lean")
```

[Bishnoi, D'haeseleer, Gijswijt and Potukuchi, v3, proof of Theorem 1.1](https://arxiv.org/pdf/2301.09457v3#page=11) use random points against all binary flats of given codimension. Here the small count of configurations below one top is essential to this price. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) use weight intervals for monotone functions and fixed savings. The transcript of this particular affine-rank selector and its cost need separate checks.

I searched program, historical, semantic and academic indexes for rank selectors and affine blocking sets. I checked the [journal identifier](https://doi.org/10.1112/jlms.12938) and preprint of the blocking paper in both citation directions, and both arXiv and DOI forms of the negation preprint. The local history index warned of staleness. S2AG CS v2 (2026-11-10) has citing years from 2020, Crossref-to-arXiv is from July 2026, arXiv updates run through 2026-12-25 and the negation paper has a selected OpenAlex update on 2026-12-26. The primary checks used the linked preprint versions. Edition and citation coverage remain incomplete. No priority judgment follows.

**Decision for the circuit obligation.** For $`2^j=O(P/\ell)`$ the ratio is at most $`2^j+(2^k-2^j)/h=O(P/\ell)`$. A next test should isolate a property forced by growing savings that this fixed-saving selector lacks. The review supplies no stronger lower bound or new saving.
