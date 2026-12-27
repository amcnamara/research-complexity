# How many private choices can fast acceptance avoid?

ONLINE · Candidate proof · [Physical construction](certificate.md) · [Lean cover inequality](Labels.lean)

## Statement

Use [the single-verdict model and target (1)](certificate.md#the-machine-and-the-quantifiers). Binary choices are the only nondeterminism. A transition that can take two branches costs a guess on either branch. A private choice can be remembered only in the control or on the work tape. Assume **soundness** on all inputs and paths. We allow arbitrary ambiguity. An accepting path can use at most one submission. Its predicate at each length tests equality on every edge of a fixed matching. The following bounds also hold for a single test of membership in any fixed binary affine subspace at each length, including constant conventions.

Draw $n$ independent fair pairs. For every fixed $`0\lt\eta\le1`$ and $`0\lt\epsilon\lt\eta/4`$, let the time bound be $`T=n^{2-\eta+o(1)}`$. Outside mass $`2^{-\Omega_{\eta,\epsilon}(n)}`$, **every** accepting path with at most $T$ steps

* submits and receives YES,
* needs more than $`(\eta/4-\epsilon)n`$ binary guesses, and
* in the matching case has more than $`(\eta/4-\epsilon)n`$ distinct equality edges across a suitable split of the query positions.

In particular, for $`T=n\,\mathrm{polylog}(n)`$ the coefficient in the guess bound can be any fixed constant below $`1/4`$. These estimates hold also conditional on a positive input. Indeed the lag matrix has rank $`n-1`$ by its lag-one subdiagonal, so the positive probability is $`(1-2^{1-n})/2`$ for $`n\ge1`$. The statement bounds even the existence of a short accepting certificate with few choices. It imposes no cost on a path that rejects correctly.

## A cut with linear rank

Let $`p=\lceil\log_2 n\rceil`$ for $`n\ge2`$. Suppose the pair positions are partitioned into parts of size at most $H$. By [the two-color estimate (4)](../tape-online-mask/rank.md#two-colors-on-many-parts) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`, there is a coloring of the parts by two owners such that the binary mixed rank $r$ of (1) satisfies

```math
r\ \ge\ R=\frac14\left(n-\frac{n\log_2 H+2^p-1}{p}\right).
\qquad (4)
```

Here are the ingredients. A part of size $a$ contains at most $`a\log_2 a`$ directed edges of the form $`t\to t+2^j`$. Split indices by low bits successively. At level $j$ an internal edge of lag $`2^j`$ joins different children of one prefix class of low bits. For child sizes $u,v$ there are at most $`2\min(u,v)`$ such edges because every vertex has degree at most two at this lag. This is at most $`(u+v)\log_2(u+v)-u\log_2 u-v\log_2 v`$ by binary entropy concavity, using zero for $`0\log_2 0`$. Sum through the tree. Thus among the $`np-2^p+1`$ edges there is a single lag with at least $`4R`$ edges between parts. A coloring separates at least half these by averaging.

For the mixed rank let $A$ be the matrix of all lags over the binary field and $D$ the diagonal indicator of the first owner. The rank of $`DA+AD`$ equals the mixed rank, since the two off-diagonal blocks give independent terms between the two owners' data and request variables. For the chosen lag $`l=2^j`$, retain at least half the separated edges by fixing bit $j$ of the destination to one common value. On destinations $i$ and corresponding sources $`i-l`$ the resulting minor in increasing order is unit upper triangular. In a lower entry of row $i$ and column $`k-l`$, $`i\gt k`$, a nonzero would require $`i-k=2^a-2^j`$ with $`a\gt j`$. That difference flips bit $j$. This proves (4).

For a rectangle on the two projections that contains only positives, its uniform mass is at most $`2^{-r}`$. In fact write (1) as local terms plus $`x^{\mathsf T}My`$ in the two sides' variables with $`\mathrm{rank}(M)=r`$. Subtracting the four values at two choices from each side shows the two difference spans are orthogonal under $M$. If the left dimension is $b$ and its difference span has dimension $d$, its image under $`M^{\mathsf T}`$ has dimension at least $`d-(b-r)`$. The right span is orthogonal to this image. The sum of the two span codimensions is therefore at least $r$, and each projection fits in a translate of its span. This argument needs only soundness of the whole rectangle.

## Records that do not store guessed values

Normalize an early decision by draining to the marker with no new guesses, submissions or work moves. The extra $`n+1`$ steps are harmless. Work from an actual accepting path of at most $T$ original steps and put

```math
w=\left\lceil(1+T/n)p^2\right\rceil,\qquad
H=wp^2 .
\qquad (5)
```

Use the [slab and piece accounting](../tape-scale-queries/queries.md#group-visits-as-in-the-single-output-proof) at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27`. Tile the work line by width $w$, choosing one of the $w$ shifts with at most $`T/w`$ crossings. Each work move crosses a tile edge for only one shift. Assign a step, its possible input consumption, private choice and append to the old work cell. In each slab's own order, start a new piece just after each $H$ consumptions, provided some slab step remains. One piece may span arbitrarily many returns. A visit is a maximal consecutive run of steps from one piece. There are at most

```math
V=1+\lfloor T/w\rfloor+\lfloor n/H\rfloor
\qquad (6)
```

visits, and at most $`\lfloor n/H\rfloor`$ internal piece splits across all slabs. A crossing on a splitting step is counted at most twice in this upper bound.

Log the shift and the following data.

1. For each visit in time order save its slab and piece, duration, entry and exit state and work head, the two input cursors and held symbols including the marker. Include the verdict and the **number** of private choices in each visit. No private values are in this record.
2. Save the slab contents after the last step of each nonfinal piece of a slab. Until the next step of that slab, no other slab can have changed those cells. The first piece starts blank. Consecutive pieces of the same slab can share the snapshot even if the head leaves at their split.
3. If there is a call, log its length, reply, submitting visit and local step, and each visit's number of appended bits contributing to that word. Thus the record gives a partition of query positions into consecutive runs by visit. Discard any never-submitted bits for the argument, since they cannot be read. A path with no call has its own flag.

Each visit's half-open cursor interval gives its consumed positions. All the pieces of positive size partition the input positions into sets of size at most $H$. Assign the pieces by (4), canonically from the record, breaking ties in any fixed order. Zero-consumption pieces may be assigned to either side by a fixed rule. This also assigns every submitted position to one of the two owners. No extra bits are needed to describe these choices.

Coordinates, indices, durations and counts are bounded by a polynomial in $n$. With constant state and alphabet sizes the total record cost is at most

```math
D_n=O\big((V+1)\log_2 n + w\lfloor n/H\rfloor\big)=O(n/p+p)=o(n) .
\qquad (7)
```

For example one may use fixed-width fields padded through (6) and a separate array of slab snapshots, in order of their split events. Each uses a constant times $w$ bits. No complete slab is saved per visit. In (5), $`\log_2 H\le(1-\eta+o(1))\log_2 n`$, so $`R\ge(\eta/4-o(1))n`$.

## Soundness of all compatible mixtures

Fix a realized record. For each owner take any local history projected from an actual path with that record. The other owner can come from a different such path. Within an owner, keep all its pieces from its own donor. A visit sees its own consumed input symbols. If it also reads the held symbol at its exit cursor without consuming it, that symbol is fixed by the log and agrees with the eventual consumer's symbol or the marker. Indeed successive visits with no consumption of that symbol have the same logged held symbol at that cursor. This covers arbitrarily long pauses. Entry states and heads agree. The old cell receives the write, so on reentry work contents come from the same piece or its recorded incoming snapshot. First visits of slabs start blank. Induct over the visits to reproduce the donors' transitions, including their private choices. No clock can disclose the time spent elsewhere.

The buffer is invisible. Up to submission its bits come exactly from the chosen fragments. If their assembled word gives the logged reply, the submitting transition and all later transitions can proceed as logged. In particular an arbitrary mixture **satisfying the one test**, or any mixture in a no-call record, has some accepting path. Soundness makes its input positive. It is unnecessary that a new run reselect the shift, or that a path be unique. Arbitrary mixtures can change the reply and are never assumed to pass.

## Treating the two replies separately

For a matching YES, require all pairs internal to an owner to agree. Give that owner the string of its endpoint bits on the crossing edges in fixed edge order. Agreement is exactly equality of the two labels with the local checks passed. For an affine test $`L_1 u+L_2 v=b`$ of the two submitted fragments, with $u,v$ grouped by owner, use $`L_1u`$ and $`b+L_2v`$ as the labels. Use an independent set of at most the query length many equations. Constant predicates are immediate.

**NO and no call.** A negative matching has an unequal edge as a witness. Fix that edge and its two values. For an affine rejection, fix one violated equation and the two local contributions to it. In either case each side can vary arbitrarily within its projections from those paths. All resulting mixtures give the same negative reply, hence the entire product is positive. There are at most $`2(T+1)`$ witness choices per record, also covering the constant case. No call needs just one rectangle. Consequently the total mass of inputs with any such fast accepting path is at most

```math
2^{D_n}\,2(T+1)\,2^{-R}.
\qquad (8)
```

This bound has no dependence on the guesses. It also explains why negative replies cannot simply be pasted without a witness.

**YES.** For each common label $l$ realized by actual accepting paths with this record, take the product of the two input projections of those paths. Call the two projection masses $`a_l,b_l`$. Projections use the uniform law on their own coordinates. By the mixing argument each product is positive, so $`a_l b_l\le2^{-r}`$. The products cover all recorded inputs and may overlap. If $k$ matching edges cross, there are at most $`2^k`$ labels. This already bounds the record mass by $`2^{k-r}`$.

Let $`g_1,g_2`$ be the sums of the logged private choice counts for the two owners. Fix one side's input projection. **Its possible labels number at most** $`2^{g_i}`$. To see this, compare two actual histories agreeing on this projection and on the private choice strings of every visit of this side. Visit lengths and choice counts are fixed. All ordinary entry data are fixed or inherited within that side as above. The logged bit is given at the one submission. Once its own choices are fixed, the local control is deterministic and so its emitted fragments are identical. There is no invisible advice about the donor on the other side. This proves the claimed incidence bound even though the same projection may admit many histories. Thus $`\sum_l a_l\le2^{g_1}`$ and $`\sum_l b_l\le2^{g_2}`$.

By Cauchy–Schwarz the square of the mass covered by this record is at most

```math
\left(\sum_l a_l b_l\right)^2
\le \left(\sum_l a_l\right)\left(\sum_l a_l b_l^2\right)
\le 2^{g_1+g_2-r}.
\qquad (9)
```

So the total mass of inputs having a fast YES acceptance with at most $g$ guesses is at most $`2^{D_n+(g-R)/2}`$. The analogous bound with at most $k$ crossing matching edges is $`2^{D_n+k-R}`$. Taking $`g,k\le(\eta/4-\epsilon)n`$ and using (8) proves the theorem. The witness cut here is selected for a path from its record. No fixed split of all possible queries is presumed.

## What changed from deterministic replay?

In [the deterministic argument](../tape-online-replies/visits.md#exact-form-of-a-class) at `c5d406f07184d9442e08a01a52454af20279c827`, each projection defines its submitted fragments once the record is fixed. Private guesses turn a single label into a set of possible labels. Even unambiguity for a **joint input** does not fix one projection's label across different partners. Inequality (9) quantifies that loss. In particular the branch choices necessary on most positives cannot be recovered just by telling the machine the single accepting verdict or a short chronological choice count.

The same proof works if the counts in (9) stop immediately after the final contributing append on each side, by recording the visit and step of that side's final append and the partial choice count on its last such visit. An owner with no appends has a constant fragment. These extra fields cost $`O(\log n)`$. No choices after that point can enlarge its label set. In particular a large branching tree **after** receiving the reply cannot account for the separation.

## Checked part

[Labels.lean](Labels.lean) proves `label_sum`, `incidence` and `covered_mass`. The last lemma bounds the squared mass of any nonnegative weighted function covered by products of nonnegative functions on separate variables with the indicated per-label caps and pointwise incidence bounds. Take indicator functions and uniform probabilities here. It includes the overlap step and requires no disjointness. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. From the repository root with the adjacent library built, use

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-guess/Labels.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

The choice of cuts, rank bound, uniform law, path argument and asymptotics are hand proofs.

## The literal-copy cost and its limit

There is a sharper bound for a restricted form of certificate. Suppose the consistency check certifies literal input copies, and on the unique consistent transcript the answer is an XOR of functions, each on copies of bits at at most $h$ original pair positions. Suppose each function is charged at least one binary guess per distinct position it uses, **summed across functions**. The position sets and functions for this representation are fixed at each length. This covers the [grouped windows](certificate.md#fewer-guesses-by-reusing-a-window) with one function per column, $`h\le 2^{d+1}`$, and both bits copied. It allows arbitrary computation within one column.

Every lag edge $`t\to i`$ must appear in some position set. Otherwise taking the mixed binary difference in $`x_t,z_i`$ would annihilate every summand, but (1) gives one. A set of size $a$ contains at most $`a\log_2 a`$ lag edges, as proved above. For $`h\ge2`$ and $G$ guessed bits it follows that

```math
np-2^p+1\le G\log_2 h .
\qquad (10)
```

For polylogarithmic $h$ this matches the grouped bound up to constants. The direct order can use one function per edge, with one guess for its source and the other bit read directly. That variant lacks the stated two-position charge, though a constant-factor change covers it. In general a guessed bit could encode a function of many positions or be reused across summands. Equation (10) does not settle the unrestricted gap between the linear lower bound and the near-linear-time upper bound.

## Finite tests

Run `python3 -B covers.py` here. [This audit](covers.py) checks the piece and visit inequalities on 48,600 enumerated walk and parameter cases. It includes 2,169 with a piece spanning multiple visits and 16,344 with a visit consuming nothing. It checks the snapshot accounting on synthetic cell writes and the position partition. It tests all 262,144 pairs of three-label incidence patterns on two three-point spaces, including 167,398 with overlapping rectangles, using the largest actual rectangle for the cap. It checks the internal edge estimate on 16,369 nonempty position subsets. These tests isolate the geometry and the finite inequalities. They do not prove the behavior of arbitrary machine control.

The [earlier rank audit](../tape-online-mask/rank.py) rerun as `python3 -B ../tape-online-mask/rank.py` checks 8,188 cuts, 26,441 partitions, 358,660 colorings up to reversal and 104,976 signed rectangle comparisons. The [earlier price audit](../tape-online-replies/prices.py) rerun as `python3 -B ../tape-online-replies/prices.py` checks equality labels over 1,365 splits.
