# A common set of positive inputs forces work on one completion

**REUSE · candidate.** Let $`m=2^d`$ for integral $`d\ge1`$. Use zero-based indices, binary logarithms and the format

```math
1^m0\,D\,b,\qquad D=x_0z_0\cdots x_{m-1}z_{m-1}\,y,\qquad
\pi(i)=2(i\bmod(m/2))+\lfloor 2i/m\rfloor .
```

Here $`x,z,y`$ have $`m`$ bits each and $`b`$ is one bit. The exact language rejects malformed inputs. At zero require $`x_i=y_i`$ for every $`i`$. At one require $`z_i=y_{\pi(i)}`$ for every $`i`$. Write $`D(u)`$ for the unique common positive with $`y=u`$. It contains three occurrences of each seed coordinate in three different physical positions.

More generally let $`A_b`$ be the set of accepted **data words** at the given header, length and selector. Require

```math
\{D(u):u\in\{0,1\}^m\}\subseteq A_0\cap A_1,\qquad
|A_0\cap A_1|\le 2^{m+\delta m/d}. \qquad (1)
```

The intersection identifies the two copies of the data domain by deleting the selector. The full inputs with different final bits are distinct. In the exact example $`|A_b|=2^{2m}`$ individually and $`\delta=0`$ works.

Use a fixed deterministic finite control, a pausable read-only one-way binary input with permanent endmarker and one initially blank two-way work tape with fixed finite alphabet. Each step sees the current symbols, can write the old work cell and moves each head by at most one. There is no clock, position oracle, reset or intermediate output. Allow arbitrary common preparation of control, head and tape depending on the header and length through the step advancing past its delimiter. It must give correct answers on all data and both selectors. Count unit work moves $`M_b`$ from this cut through the single answer at halt, including on the endmarker. Drain after any early answer with stationary work head, preserving that bit.

**Theorem.** Fix $`0\le\delta\lt1`$. For every such machine, at all sufficiently large admissible lengths satisfying (1), for uniform $`u`$,

```math
\Pr\left[\max_{b\in\{0,1\}} M_b(D(u))\lt
a_{M,\delta}\frac{m^2}{d\log(2d)}\right]\le 2^{-(1-\delta)m/(8d)}
\qquad (2)
```

for a constant $`a_{M,\delta}\gt0`$. The exceptional bound is uniform over valid preparations. The exceptional set can depend on the machine and preparation. Both runs accept on **every** sampled seed. We never ask for more than one answer on either run.

## One pair of records

Let $`q`$ count the normalized states and $`g\ge1`$ bits suffice per work symbol. Set

```math
\kappa=1-\delta,\quad \eta=\kappa/4,\quad
W=\lfloor\kappa m/(64g)\rfloor,\qquad
c=\left\lfloor\frac{\kappa m}{128d\log(2d)}\right\rfloor .
```

Partition the work tape into intervals of $`W`$ cells, using one of the $`W`$ offsets from the prepared head. Call these intervals tiles. At one common offset suppose both runs cross tile boundaries at most $`c`$ times each.

For each run save the crossings in order through halt. Save the direction, post-step state, total number of ordinary symbols advanced past since the cut, and symbol now exposed, possibly the marker. The crossing step, including its write and any input advance, belongs to the departing tile. Visits run between successive boundaries, with a final visit through halt that can be empty. The ordinal counts determine their consumed input intervals since both paths drain. Directions determine every entry position. Departure cells also follow from the directions. No time or number of input stalls is encoded.

Label a data position by the tile of its **advancing step**. The vector of labels is determined by either record. The histories through the step advancing past the last bit of $`y`$ coincide, since this step cannot inspect $`b`$. The records may disagree about the newly exposed bit at that step. They may differ arbitrarily thereafter.

Let $`X_i,Z_i,Y_j`$ denote the three lists of labels in data order. If any tile owns more than $`\eta m`$ positions of $`x`$, choose the first such tile in spatial order. Split just that label at the advance past the last interleaved bit $`z_{m-1}`$. The step belongs to the earlier part. Save the tile's $`W`$ symbols just after this step, even when the head is elsewhere. Insert a visit boundary there on both paths. Save the common state, head offset in its current tile, exposed symbol and the place of the cut among the crossings, marking simultaneity if needed. Use the post-write snapshot in a tie. Call this the heavy case. Otherwise keep all labels unchanged.

## Simultaneous substitution

Let $`E`$ be the nonempty set of seeds giving the same pair of records at this offset, including the extra fields when needed. Choose **one seed per label** from $`E`$. Reuse that choice for all visits with this label on both paths, including visits consuming no data. Form one data word by taking each position from its label's chosen seed.

For either selector the resulting input admits a replay of all visits, in order, from the chosen donors for that selector. A visit consuming $`[i,j)`$ sees only these symbols and possibly the symbol at $`j`$. That symbol agrees because the exit record fixes it, or the run ends on the marker. This holds even if several visits in a row advance nothing. For an exit exposing the selector, agreement is required only within that selector's run. Each visit begins with its donor's control, cursor and work position. A tile begins with the common prepared contents. Its writes are those of its own donor, and no other tile changes it. At the sole possible donor switch on a tile, the snapshot makes the old contents agree with the new donor. These facts inductively justify every visit, including work after the selector and on the marker. Their durations need not agree across donors.

Thus the product of the label projections belongs to $`A_0\cap A_1`$. Distinct tuples of projected data give distinct physical data words because the sets of positions are disjoint. Copies of the same seed bit in different labels can now disagree. Unchanged visits to a tape cell earn no additional independent choice. Using separate donor assignments for the two selectors would lose the intersection guarantee.

## Count coordinates once per label

For a label $`l`$ let $`S_l`$ contain the distinct seed coordinates occurring there. Reading that label's data is equivalent to reading the restriction of $`u`$ to $`S_l`$, even with repeats. Let $`t`$ count coordinates seen at two or more distinct labels. The product just proved satisfies

```math
|A_0\cap A_1|\ \ge\ \prod_l |\mathrm{proj}_{S_l} E|
\ \ge\ |E|^2\,2^{t-m}. \qquad (3)
```

For two colors this follows already by bounding the fibers of each projection by $`2^{m-|S_l|}`$. For all labels add a virtual observation of the $`m-t`$ unsplit coordinates, with at most $`2^{m-t}`$ values. Every coordinate can now be read from each of two distinct observations. The double cover inequality gives a product at least $`|E|^2`$ including that observation.

Here is a direct proof. More generally require that every distinct pair of seeds is separated by a binary test readable separately from two distinct observations. Induct on $`|E|`$, with the result immediate for zero or one. Use such a test to partition $`E`$ into two proper parts of sizes $`r,s`$. The two distinguished observations have disjoint images between the parts, of respective sizes $`a,c'`$ for the first and $`b',e`$ for the second. Bound the product of the other image sizes on each part by their product $`T`$ on $`E`$. Induction gives $`r^2\le ab'T`$ and $`s^2\le c'eT`$. Hence $`2rs\le(ae+c'b')T`$ and $`(r+s)^2\le(a+c')(b'+e)T`$. This is the finite cover step in [Projection.lean](Projection.lean). Applied to coordinate sets it is a case of the [uniform cover inequality following Theorem 1](https://ems.press/content/book-chapter-files/27247?nt=1#page=4) of Bollobás and Thomason, after discarding surplus occurrences.

## Many coordinates must split

In the heavy case $`t\gt\eta m`$, because every chosen first-word position has a copy in $`y`$ after the label change. In the other case let

```math
H=\#\{i:X_i\ne Z_i\},\qquad R=\#\{j:X_{2j}\ne X_{2j+1}\}.
```

Each of $`H,R`$ is at most $`c`$. For each count separately, take the disjoint intervals from the old work position of the earlier advance to the old position of the later one. Different labels require a crossing, including possibly the work move on the earlier advance. The two families may overlap each other.

Start at uniform $`i`$ and repeatedly rotate the $`d`$ digits left by one via $`\pi`$, then replace the low digit by a fresh fair bit. Each step preserves uniformity and after $`d`$ steps the result is independent uniform. In the rotation, $`X_i`$ and $`X_{\pi(i)}`$ can differ only when $`X_i\ne Z_i`$ or coordinate $`\pi(i)`$ splits, since $`z_i`$ and $`x_{\pi(i)}`$ both copy it. This costs probability at most $`(H+t)/m`$. Replacing the low bit changes a label with probability $`R/m`$. If $`p_l`$ are the label frequencies on $`x`$, then

```math
1-\eta \le 1-\sum_l p_l^2 \le d(H+t+R)/m,\qquad
t\ge (1-\eta)m/d-2c\ge(\delta+\kappa/2)m/d. \qquad (4)
```

This step uses the interleaving. Neither the ownership labels nor the position of the head are assumed independent of the data.

## Tail and the single charged run

By (1) and (3) a class occupies at most $`2^{(\delta m/d-t)/2}`$ of the seeds. Each record has at most $`3m+1\le4m`$ ordinary advances. Its crossing counts are weakly increasing. The number of pairs over **all** offsets before the heavy supplement is at most

```math
U=W\left((c+1)(6q)^c\binom{4m+c}{c}\right)^2 .
```

For fixed machine and $`\delta`$, the binomial bound $`(e(4m+c)/c)^c`$ gives $`\limsup (d/m)\log U\le\kappa/64`$, since $`\log(d\log(2d))/\log(2d)\to1`$. Eventually $`\log U\le\kappa m/(32d)`$. The heavy supplement costs at most $`3qW(2c+2)2^{gW}`$ choices, since it is shared through the common cut. A union bound over all pairs with both crossing counts at most $`c`$ at any one offset gives mass at most

```math
U\left(2^{-\kappa m/(4d)}+
3qW(2c+2)2^{gW+(\delta m/d-\eta m)/2}\right)
\le 2^{-\kappa m/(8d)}
```

eventually, using $`gW\le\kappa m/64`$. Saving a snapshot on light paths too would invalidate this estimate.

For every remaining seed, at each offset at least one of the runs crosses more than $`c`$ times. Every unit work move crosses in exactly one offset. Hence $`2\max_b M_b\ge M_0+M_1\ge W(c+1)`$, proving (2), for example with $`a_{M,\delta}=\kappa^2/(32768g)`$. Common motion counts at most twice. The cost may precede the selector.

The same proof works with an arbitrary fixed prefix in place of the header, if the suffix data follow the same order and (1) holds conditional on that prefix. A copy of the sampled seed in a freely read prefix destroys the common-start premise unless the remaining conditional support is still large. More generally if only $`2^{m-h}`$ common seeds are supplied, the calculation for that source loses a factor $`2^h`$ on its uniform conditional probability.

## Prior tests and verification

The common-offset argument, shuffle route and the selective snapshot build on [the one-bit parity control](../tape-reuse-bit/bit.md) at `76a66bce8b3664a6714ee823c2746c92bfbcd58b`. The [two-slot proof](../tape-reuse-many/base.md) at `b9d2fe5f28c69d5d9e1bf7d4231366f5570d1cd8` used two projected sets on a single path. Here one assignment per label serves both completed paths, and only their common accepted data need be sparse. The gain in (3) uses the dependence from repeated coordinates, a term isolated in the general [joint record comparison](../tape-window-joint/joint.md) at `ef3909e55d7eb07fa088085c8a83b7cb22454ec9`.

The supervisor proposed paired replay and reported an independent check of the two-color count on 5,308,470 cases at widths two and four. That test covers the projection estimate alone. Run `python3 -B formal.py` here with the sibling math checkout. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` check `CommonPositive.doubleCover` with `propext`, `Classical.choice` and `Quot.sound`. Reading restrictions as observations, adjoining the virtual observation and all tape, counting and asymptotic steps outside that lemma are hand arguments.
