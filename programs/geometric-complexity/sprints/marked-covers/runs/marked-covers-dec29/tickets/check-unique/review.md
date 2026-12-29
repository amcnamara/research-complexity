# Independent check of one connected class per vector

**Confirmed for the stated marks problem.** For each unary $`n\ge0`$ the same oriented plat on $2(n+3)$ strands with $2401n+970$ literal crossings works for all the words. Its preferred $1/15$ filling is a closed hyperbolic integral homology sphere. There are $`2^n`$ connected five-sheeted classes over this fixed base, each with $120$ labelings. The zero-bit case gives one class. The polynomial variant follows too.

I checked the default pin of [single-fibers](../single-fibers/construction.md) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2` including its printer and result. The test was frozen before reading that evidence. I had reviewed six related tickets on the original fibers, geometry, peripheral period, orbits and loops, with substantial exposure to the conventions and methods. The specific tuple classification and exact length were new to this review. My main risks were a spurious closing tail, an unnoticed stabilizer and an incorrect longitude. I used terminal deletion, a separate face argument and an oriented sweep of the expanded printer output. The finding is limited to the assigned question. It does not evaluate the parent's separate obstruction or lower bounds.

## Closure before and after filling

I use the front basing and right-over-left positive crossing $`R(u,v)=(v,v^{-1}uv)`$ of the [local statement](../single-fibers/block.md). At each oriented undercrossing with sign $r$ and ordinary over-meridian $v$, append $`v^r`$ to the raw transport, multiplying in path order. The new label after transport $B$ from $d$ is $`B^{-1}dB`$. To compute the preferred longitude locally, append $`u^{-r}v^r`$ instead, where $u$ is the incoming ordinary meridian. This gives $`d^{-w}U`$ around the circuit for raw product $U$ and writhe $w$, by moving each correction through the preceding transport. See [Eisermann, Theorem 3.1, p. 319](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16).

For a knot exterior the meridian generates first homology and the preferred longitude dies there. Filling on $`\mu\lambda^{15}`$ kills the generator. The closed orientable manifold has sphere homology by duality. Thus every five-sheeted action has trivial sign. In $`A_5`$ the only element orders are $1,2,3,5$. Consequently $`\mu^2=\lambda^{-30}=1`$ in the image. Killing the meridian kills all Wirtinger generators. Every other action has all meridians in the set $C$ of fifteen double transpositions. This exclusion uses the slope directly and applies on both sides of the diagram change.

Write $b=n+3$. For clarity first use ordinary closure on $b$ downward strands. Every signed letter $`\epsilon j`$ becomes the three letters $`-(2j-1),2\epsilon j,2j-1`$ with adjacent caps. Compare [Cavicchioli and Lambropoulou, v2, §3.1, equation (1)](https://arxiv.org/pdf/2308.07291v2#page=5). Odd positions point down at both ends. In each triple the two additional crossings take a return under two downs, with opposite contributions to writhe. The ordinary down crossing has its original sign and the returns resume their lanes.

For down labels $`d_j`$ at the top, write $`d'_j`$ for final labels. A downward sweep uses the inverse geometric label on an upward lane. At the triple the downward return multiplier is $`a^{-1}v`$ where $a,v$ are the old and new first down labels of the affected pair. This is the right change in the down prefix product through position $j$. All other prefixes are unchanged since $R$ preserves pair products. Thus the whole multiplier $`t_j`$ equals the initial prefix inverse times the final prefix. The cap requires $`d'_j=t_j^{-1}d_jt_j`$. If previous positions agree then $`t_j=d_j^{-1}d'_j`$, forcing $`d_j=d'_j`$. Induct from the left. Conversely ordinary closure gives every $`t_j=1`$. This proves bijection with the top tuple preserved and identity transport on each physical return. The common starting point is down port one.

## Delete the last strand first

Use the ordinary word in [family.py](../single-fibers/family.py). At step $i$ let $q=i+1$. Its insertion and shuffle are

```math
G_i=R_{q+1}^{-4}R_q^{6}R_{q+1}^{5}R_q^{-6},
\qquad S_i=R_{q+1}R_q .
```

The word consists of all $`G_iS_i`$ in increasing order, the inverse shuffles in decreasing order and the seed $`(R_1 R_2)^5`$. The literal counts below include both halves of every cancellation.

**Local input checked independently.** [audit.py](audit.py) uses all permutations on five points with rightmost factor applied first. The function `local` tests all $`15^3`$ triples $(x,y,z)$ without quotienting by conjugacy. On a positive step update the left physical label by conjugation by the right, append the right label to the left path and exchange positions. On a negative step update the right using the inverse left, then exchange. Retain a triple on equality of the last output with $z$ alone. The complete table is summarized by

| Condition | Ordered pairs | Retained third labels |
| --- | ---: | --- |
| $`o(xy)\ne5`$ | $105$ | $y$ |
| $o(xy)=5$ | $120$ | $y$ and the unique other $`z\in C`$ commuting with $y$ with $o(xz)=5$ |

Here $o$ denotes order. Every retained triple has identical output labels in position, physical origins $(1,3,2)$ and path products $`p_1=1`$, $`p_2p_3=y`$, where subscripts refer to inputs. These assertions are finite exhaustive tests with the loop bounds and predicates in the script. The parent's matching proof gives the same table by hand. In particular for commuting $y,z$ the first four crossings undo on each strand, the six-crossing block takes $y$ to $a$, and closure requires $`(az)^5=1`$. The central five crossings then return labels in position. Their two products in continued order multiply to $a$. Undoing the six-crossing block transports this back to $y$. The extra writhe is one.

**Induction.** For $`n\ge1`$ cancel the adjacent $`S_nS_n^{-1}`$ for this argument. The last input $`z_n`$ reaches $`G_n`$ untouched. No remaining inverse shuffle or seed letter uses its final position. Hence closure there imposes exactly the local third-output test. Physically, follow input two through output three, its ordinary return and input three to output two. Input one goes to output one. Deleting this splice leaves precisely the word for $n-1$. Conversely insert it at that cut with any retained label. This proves both directions of closure, with no choice of a new conjugating frame. Even before specifying labels the swap splices the fresh strand into the old circuit. Since the seed has bottom origins $(3,1,2)$, every closure is one knot.

At the second path of this splice let the old raw product along the knot split as $B F$ with $B$ the transport up to that input, starting at $`D=d_1`$. The first path has trivial change. With $`y=B^{-1}DB`$ the correction is exactly

```math
D^{-(w+1)} B y F=D^{-w}B F .
```

This uses physical continuation, including the passage through the last return. It holds at each deletion regardless of where the other path lies on the circuit. Thus the entire preferred longitude is that of the seed.

To identify the options in the original coordinates, put $`X=d_2`$, $`Y=d_3`$ and $`H=z_1\cdots z_{i-1}`$. Each preceding insertion restores the pair in position and its shuffle takes the third label over both members. The incoming pair is therefore $`H^{-1}(X,Y)H`$ componentwise. The table is equivariant. Its possible values at the initial pair are $Y,Z$ with $YZ=ZY$, taking $Z=Y$ in the one-choice case. The first choice commutes with both, so conjugation by the new prefix fixes both. Induction proves that all and only lists over those same values are legal. In particular no tail can repair a failing seed.

## Seed, orbits and words

The separate `seed_test` follows the three individual paths through the ten positive crossings, requires ordinary closure and evaluates the slope after subtracting writhe ten. Among $`15^3`$ tuples it finds precisely the $15$ constant triples with preferred value $1$ and $120$ translates of

```math
(D,X,Y)=((12)(34),(13)(25),(12)(45))
```

with preferred value $D$ in the indicated labeling. Only the second set passes. One can check exhaustion algebraically. With $P=DXY$, one pair of crossings rotates the triple and conjugates its old first label by $P$. Five rotations give $`D=P^{-1}YP`$, $`X=P^{-2}DP^2`$ and $`Y=P^{-2}XP^2`$. Consequently $`P^5`$ centralizes all three. When $`P^5\ne1`$ its centralizer in $`A_5`$ is abelian (cyclic or the Klein four), forcing equality since all three are conjugate in the image. When $`P^5=1`$, the product $P$ has order five, as $P=1$ would force equality and give product $D$. Now $`A=P^2D^{-1}`$ satisfies $`A^3=P^6Y^{-1}X^{-1}D^{-1}=1`$. It cannot be identity, so it is a three-cycle. Since $`AD=P^2`$ is transitive, the support of $A$ must meet all three $D$-orbits. That gives at most eight choices for fixed $D$, and $`P=(AD)^3`$ determines the triple.

For the displayed triple $P=(15324)$ is already transitive and substitution verifies the three equations. In each rotation the first strand acquires multiplier $`a^{-1}P`$ for its current label $a$, while the other two pass over. After $k$ such events in circuit order the accumulated product is $`D^{-k}P^k`$ by the transport rule. All five events occur once, so the preferred value is $`D^{-15}P^5=D`$ on this orbit. A constant tuple has raw product $`D^{10}`$, hence preferred value one. A relabeling stabilizing the triple fixes the unique fixed point of $D$ and commutes with $P$, hence fixes every point. This gives the full $120$ tuples without assuming a free action on all assignments. The constant seed permits only a constant tail. The surviving seed has $o(XY)=5$ and $Z=(15)(24)$. Thus appending $Y$ for zero and $Z$ for one gives one free orbit per vector. There is no independent relabeling of later entries. The all-zero vector still has a transitive seed. The remaining trivial action is disconnected. Top labels determine all Wirtinger images, and simultaneous relabeling is exactly isomorphism of the actions over the fixed base.

Take the two words $`d_{3+i}d_3^{-1}`$ and $`d_{3+i}d_{3+j}^{-1}`$ for singles and pairs respectively. With $h=ZY=(14)(25)$ their values in that same labeling are $`h^{x_i}`$ and $`h^{x_i-x_j}`$. Moved points divided by four give precisely $`x_i`$ and $`x_i\oplus x_j`$ simultaneously. The inverse compares each tail entry with the third on any labeled input. The forward algorithm appends the specified entries and propagates them through the actual letters. Neither map needs a score or search. There are $n(n+1)$ word letters. With cuts, cap matchings, directions and all indices the bit cost is $`O((n+1)^2\log(n+2))`$, with deterministic polynomial printing and conversion. No geometric locality follows from word length.

## Exact linear diagram

Here and below the cited sibling constructions are at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`. I checked the [linear diagram](../linear-diagram/proof.md) and [period](../framed-period/period.md) hypotheses on this printer. Use an increasing even row through $2b-2$, an increasing odd row through $2b-3$, the literal source, and a final copy of the even row. The rows initially have exponent zero. With $`s_j=(-1)^j`$ give each zero slot exponent $`60s_j`$, retain an agreeing letter and replace a disagreeing one by $`59s_j`$. All are congruent modulo $60$ to their inputs.

**Peripheral check.** For two geometric down-sweep labels with product $p$, repeated positive crossings preserve $p$. Each time a physical strand of current label $u$ passes under, its multiplier is $`u^{-1}p`$. Thus starting with $a$ its product after $k$ underpasses is $`a^{-k}p^k`$ by conjugation and induction. In $60$ crossings each strand goes under $30$ times and returns to its position, with product one for all $`A_5`$ labels. Inverse crossings undo the transport. Reversing an upward path inverts its multiplier. Oriented writhe changes by a multiple of $60$ because the product of the two local direction signs is constant. This proves equality of raw and preferred images for every closing tuple and equality of the closure tests in both directions. All relevant filled maps are even on both sides by homology. Wiring is unchanged and the printed top words still evaluate on exactly the same tuples.

**Face check independent of the cut argument.** Number vertical gaps by $`0,\ldots,2b`$, where gap $j$ is between columns $j$ and $j+1$ internally. Within the braid a region continues down its gap until an event of its own index separates its two portions. This follows by inspecting the four sectors at a crossing. After capping, both outer gaps and the initial and terminal portions of each even gap form the exterior face $E$. Odd gaps end inside their respective caps. There are no other identifications. Each edge separates an odd face from an even one, counting $E$ as even.

A given interior even face and odd face can share at most one edge. Their gaps must be consecutive and their height intervals overlap in one interval. Any crossing incident on the separating column ends that overlap. To check $E$, first take an odd gap strictly between the end gaps $1$ and $2b-1$. Both adjacent even gaps have their first event before any odd event and their last after all odd events. Thus contact with $E$ occurs on just one continuous edge around the top cap and one around the bottom cap. These belong to distinct odd faces since that odd index occurs. In each end gap every portion borders $E$ all along its outer column. A cap at either end merely continues that edge to the first or last adjacent even crossing. This also covers the last gap, where the same edge goes around both caps. So no face pair shares two edges.

A knot gives a connected shadow. A cut of size two would give a parallel pair in the dual, since every facial walk crosses a cut evenly. No loop occurs either. Internal edges descend between distinct events, inner caps join distinct even indices, and the outer caps reach distinct events by the initial and final rows and the first odd block. In particular the right bypass joins different occurrences of $2b-2$. In a connected loopless four-valent graph a cut vertex would give a two-edge cut by parity. A nugatory crossing or a separating two-point circle with crossings on both sides is thus excluded. This proves reducedness and primeness.

Every crossing takes the odd incoming column over the even one, and outgoing parity is reversed on each strand. Adjacent caps continue alternation at either end. The first crossing of index one has three distinct neighbors, the first and last events of the initial index-two block and the next index-one event. This excludes a standard closed two-braid shadow. The projection is nonempty. By [Samperton v4, Lemma 7, p. 5](https://arxiv.org/pdf/2201.00857v4#page=5), the reduced prime alternating knot has hyperbolic exterior. There is one torus boundary. Its meridional filling is the exceptional three-sphere. The preferred slope $(1,15)$ has distance $15$ from $(1,0)$, greater than the exceptional pair bound $8$ in [Lackenby and Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1). Thus the specified filling is hyperbolic. All these arguments apply for $b=3$.

**Count.** The ordinary word has length $25n+10$ and writhe $n+10$, hence $12n$ negatives. The source has $75n+30$ letters. Every triple disagrees with the alternating signs once at an odd slot and once more at the even slot exactly for a negative ordinary crossing. The three rows add $3(b-1)$ slots. The exact total is

```math
180(b-1)+75n+30+58(37n+10)=2401n+970 .
```

There is no need to weaken the bound. Separately, for $`n\ge1`$ the [rectangular construction](../one-filling/proof.md) applies without adding strands because $`b\ge4`$. Its bound $`24\cdot60 b(75n+30+b)=1440(n+3)(76n+33)`$ and the same peripheral calculation suffice for a polynomial alternative. Use the verified six-strand instance at $n=0$, since rectangular stabilization there would change the requested width.

## Replication and scope

The audit executes only the pinned printer as a subprocess. It obtains directions and traversal from endpoint wiring. For speed it tabulates each consecutive run on the small color alphabet by executing each crossing, without reducing the exponent. It tests both caps with ordinary oriented colors. For each closing tuple a separate pass records every physical undercrossing and walks upward arcs in reverse, checking local preferred transport against the global correction. The counts below fix the first meridian in each indicated order. All conjugates under $`S_5`$ are covered, including both $`A_5`$ classes of five-cycles.

| $n$ | Crossings | Exterior counts at orders $2,3,5$ | Filled counts at orders $2,3,5$ | Connected labeled | Classes |
| ---: | ---: | --- | --- | ---: | ---: |
| $0$ | $970$ | $9,7,11$ | $8,0,0$ | $120$ | $1$ |
| $1$ | $3371$ | $17,13,11$ | $16,0,0$ | $240$ | $2$ |
| $2$ | $5772$ | $33,25,11$ | $32,0,0$ | $480$ | $4$ |

Order one contributes just the trivial action. I expanded the surviving sets by simultaneous relabeling and removed each expected orbit, checking every printed word and the inverse on every labeling. None remained. At $n=1$ using the raw product in the slope leaves just one assignment at fixed order-two meridian, the incorrect constant one. This control detects the lost correction. I also checked all eight normalized vectors at $n=3$ and selected long tails at $n=8,19$. For all six sizes a rotation of half-edges gave exactly two more faces than crossings, no repeated dual edge, and three neighbors at the specified crossing. Deleting every event at index three produced a repeated dual edge in each control.

The pinned parent's `verify.py`, `boundary.py` and `Return.lean` passed replay. Its five printed declarations use no axioms. Independently, [Nested.lean](Nested.lean) checks the slope implication, a splice at arbitrary partial transport and the commuting choice induction. With Lean 4.19.0, `smallOrder` and `splice` use `propext`, and `fromTop` uses `propext` and `Quot.sound`. The local rule and through multipliers are hypotheses of the general algebraic argument. Diagram interpretation, the seed classification, topology, orbit and complexity claims remain outside that Lean proof. Finite traces check the implementation and the constant-size tables. The all-length conclusion uses the induction and geometric proof above.

Run from the repository root with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-unique
python3 -B "$d/audit.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Nested.lean")
```

## Prior results and decision

[Kuperberg and Samperton, Geometry & Topology 22, Theorem 1.1 and pp. 3624–3625](https://msp.org/gt/2018/22-6/gt-v22-n6-p10-s.pdf#page=2) already provide parsimonious simple-quotient counts and efficient solution correspondence on homology spheres. Their [knot coloring theorem, v1, Theorem 1.1](https://arxiv.org/pdf/1907.05981v1#page=1) treats meridian-constrained exterior counts. The extra tests here involve a specified preferred surgery, hyperbolicity, exact width and length, and short simultaneous based words. Within the checkout compare [longitude programming](../../../../../../../../branches/longitude-phase-gates.md) and [abelianized transport](../../../../../../../../branches/abelian-longitude-programming.md) at the sibling revision above. The earlier connected-sum marks and their multiplicities are separate.

I searched the program and historical indexes on plats, meridians and longitudes, semantic paper matches on colorings and alternating knots, academic titles and both citation directions, and current public results. I checked the cited primary statements. The local graph on 29 December 2026 included S2AG CS v2 of 10 November 2026 (CS links, citing years from 2020), arXiv shard 316 through 29 December and the July 2026 Crossref mapping. I queried both preprint and publication identifiers for the two counting papers, the plat conversion, Eisermann, Samperton and the exceptional surgery bound. Coverage is uneven, particularly outgoing references for the knot counts and surgery and crosswalks for Eisermann. Selected same-day S2 and OpenAlex updates leave gaps. The statements above use the linked editions. I have no priority finding for the conjunction.

**Decision for marks.** Accept this family for one class per vector and simultaneous words over the fixed base. No failed premise remains in the assigned statement. An application requiring a physical distance bound would need a separate realization of these words retaining this classification. Recheck if the seed, insertion, basing or printed slots change.
