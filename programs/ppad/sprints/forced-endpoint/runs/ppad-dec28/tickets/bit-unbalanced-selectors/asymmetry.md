# The length bound with all late selectors in one direction

**Candidate for lift.** For the ordered pair and fixed literal projections below I obtain

```math
\liminf_{k\to\infty}\frac{N}{L}\ge\frac{18}{5},
\qquad
\liminf_{k\to\infty}\frac{m}{s}\ge\frac95 . \qquad (1)
```

The [previous argument, Sections 3–5](../bit-packed-names/gap.md#3-pick-one-direction-with-late-selectors) at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364` gave this length under a condition on late selectors in **both** directions. Its bound for arbitrary layouts was $32/9$. Removing that condition improves the general lower bound on $N/L$ by $2/45$.

The important case has selectors of the second direction only early in the circuit. Their addresses must still point backwards. We use a different interval for each experiment. The slots beyond the second interval can be charged against the first count by including both arguments of any gate with many occurrences requiring a particular read. The [gate estimate](activation.md) proves this inclusion even when the two selections vary together.

## 1. Exact hypothesis and the two guarantees

Use [the ordered format](../bit-packed-names/joint.md#1-model-and-experiments) at the above revision. There are three input bits followed by binary gates, with $`s=2^k`$ wires altogether. Each gate prints two $k$-bit names of earlier wires, possibly equal, and four truth bits. The last six wires give the pair $F,G$ on three-bit labels. There is an edge $`x\to y`$ exactly when $F(x)=y$ and $G(y)=x$. The source requirements are $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. An answer is a nonzero label with exactly one incident direction. A loop has both. A label with first bit one is red.

The target is a pair $S,P$ on $m$-bit labels with the same rules. Each output has two names of bits of the input label and four truth bits. The physical lengths are

```math
L=(s-3)(2k+4),\qquad
w=\lceil\log_2 m\rceil,\qquad N=2m(2w+4).
```

A layout fixed for each size prints each target slot as a constant or a literal of one source slot. Each source position is used **at most three times** counting both polarities together. Charge every record of both maps including auxiliary records, repeated and dummy names, constant positions and unused truth entries. The sign of a literal is fixed by the layout. There is no charge for evaluating an already printed map several times. No random choices or errors are allowed in the guarantee. The randomness below chooses experiments for the proof.

Two requirements are of interest.

* On a source graph consisting of a path of six edges from zero and one isolated label, print a legal, valid target on which **every answer** has the first bit of the unique source answer. Other cases can be free.
* On every valid source print a legal, valid target with a bijection of answers preserving their source or sink direction and their first bit.

We prove (1) under the first requirement. The second implies the first immediately by restricting the input and using the bijection. We never infer a bijection from a correct bit. In particular the proof of the first requirement's cost does not assume uniqueness of the **target** answer. A source-valid target has a sink along the path from zero. On a red input the [witness used in the joint test](../bit-packed-names/joint.md#2-substituting-outputs-in-a-mutual-pair) is an edge $S(u)=v,P(v)=u$ with red $v$ and one failed composition bit $`P(S(v))_j\ne v_j`$. On a blue control no such witness exists.

## 2. Quantities fixed by the print

Work along any subsequence with bounded $N/L$, equivalently bounded $m/s$. By [the six-edge record count](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`, all but $o(sk)$ source argument positions are **good**, meaning they occur in names in three distinct target records. In particular $`4mw\ge(6-o(1))sk`$, so $`m\ge s`$ eventually and $w=k+O(1)$.

Let $R$ denote either map and $J$ the opposite. For a set $D$ of source gates count the slots of $R$ names that copy argument positions of gates in $D$, of either sign. Call this $`n_R(D)`$ and drop $D$ for the whole set. Then

```math
n_R+n_J=(6-o(1))sk,\qquad u_R=2mw-n_R,\qquad u_J=2mw-n_J. \qquad (2)
```

Fix $`0\lt\epsilon\lt1/1024`$. A target name is weak if fewer than $`2\epsilon k`$ of its slots copy source argument positions. With $`W_R`$ weak names in $R$ we have $`wW_R\le u_R+2\epsilon k W_R\le u_R+O(\epsilon sk)`$. Separate three parts of $`n_R(D)`$.

* $`\ell_R(D)`$ counts slots in records with **zero** weak names.
* $`c_R(D)`$ counts slots in the **nonweak** name of records with exactly one weak name.
* The rest are in weak names, at most $`2\epsilon k W_R=O(\epsilon sk)`$ in total.

Use the analogous counts for $J$. These are properties of the original layout. In particular we use **the same threshold** in the two experiments, even though the inputs, protected controls, selected gates and sets of fixed reads can differ.

All little-oh errors are for fixed positive parameters as $k$ grows. The constants in the displayed big-oh bounds may depend on a bound for $m/s$ and are uniform for small $`\epsilon`$. Fix a positive dyadic fraction $`\tau\le\epsilon^4`$, with $`t=\tau s`$. Reserve the first $256t$ wires and last $16t$ for the [table, controls and tests](activation.md#1-inherited-experiment). The unreserved interval is called the middle.

## 3. A directional estimate for an earlier interval

Suppose $H$ is a set of $`\Omega(s)`$ ordinary middle gates. There are $t$ middle selectors strictly later than every member of $H$, each with a copied argument having at least $`\eta k`$ good positions with majority $R$, for fixed $`\eta\gt4\epsilon`$. Majority means at least two of the three copies. Use $H$ as the ordinary set in [the gate estimate](activation.md), with enough gates for the selector injection. Write $`\bar H`$ for the complement among **all** source gates. I claim

```math
2n_R(H)+c_R(H)+\ell_J(\bar H)
\le 2mw+4u_J+O(\epsilon sk)+o(sk). \qquad (3)
```

This holds also for empty $H$ without selectors, since $`\ell_J(\bar H)\le2mw`$ then. The two extra terms on the left will account for the unselectable gates.

### A charge for one record

Use the two-free-selector experiment of [Section 1 of the gate estimate](activation.md#one-or-two-free-selectors), taking $`\beta=\epsilon`$ in its [activation rule](activation.md#3-activating-all-the-positions-of-a-gate). In this section $F$ denotes the multiset of fixed reads of $R$ by weak $J$ fields. An occurrence in $R$ is paid if its index is in $F$. Each candidate $`p\in M_*`$ from a gate of $H$ has $r(p)$ copies in $R$, of which $a(p)$ are unpaid, and $3-r(p)$ in $J$. Candidates avoid weak names, nonusable records and excluded indices in $R$.

Fix the partial injection. Assign every paid candidate slot in $R$ to one of the fields in $F$ reading its record. With a unique reader in $F$ assign all to it. With at least two, split the at most $2w$ slots over two of them so neither receives more than $w$. This counts each slot exactly once.

For each $J$ record define the following counts.

| Count | Slots or fields included |
|---|---|
| $d$ | All weak fields in the record, even those absent from $F$ |
| $T$ | All candidate slots assigned to those fields |
| $A$ | Assigned slots of active positions plus local occurrences of active positions in this $J$ record |
| $B'$ | Assigned slots from $R$ records with exactly one weak name |
| $D'$ | Slots counted by $`\ell_J(\bar H)`$ in this record |
| $e$ | Excess $`(v_C-2k)_+`$ from [the block estimate](activation.md#3-activating-all-the-positions-of-a-gate) if this record heads a block $C$, zero otherwise |

We have

```math
T+B'\le 2wd,\qquad A+D'\le T+(2-d)w,\qquad
2T+A+B'+D'\le (2+4d)w+e. \qquad (4)
```

For the first inequality each weak field receives at most $2w$ assigned slots. If its child has exactly one weak name it receives at most $w$, which can therefore be counted twice. For the second, local active occurrences occupy nonweak fields and are disjoint from the counted outside slots. Those outside slots are counted only at $d=0$.

For the last inequality, $d=0$ follows directly. A block has $B'=D'=0$ and $`A=v_C\le 2k+e\le 2w+e`$ by uniqueness of the assignments. In every remaining case with $`d\gt0`$, at least one weak field receives at most $w$ slots. Indeed an absent field receives none. A repeated index was split. A child at an excluded index or in a nonusable record has no candidates, and a child with a weak field has at most one name where candidates can occur. If all these failures are absent the parent is usable because every weak field contributed to $F$, and the children are distinct, uniquely read there, usable and concentrated in both fields, exactly the block conditions.

Thus in the remaining cases $`T\le(2d-1)w`$ and $D'=0$. We get

```math
2T+A+B'\le 2T+(2-d)w+2wd\le5dw\le(2+4d)w
```

since $`d\le2`$. With two weak fields and three names' worth of assigned slots, a whole name's worth of $B'$ can fit at equality.

### Counting by position

In the sum of $2T+A$ a candidate with $r=r(p)$ and $a=a(p)$ contributes

```math
2(r-a)+\mathbf{1}_{\mathrm{active}}(3-a).
```

For active positions this equals $2r+3$ at $a=0$ and $2r$ at $a=1$. Keep **one** of the three extra units in the first case. The deficit in the other active cases is $3(a-1)$. Summed over active gates these deficits are at most $`3\sum_g d_g`$ in [the maximum calculation](activation.md#2-one-large-unpaid-coordinate-per-gate), since the maximizing record at a gate contains distinct positions. For an inactive gate the deficit is twice its total unpaid occurrences, at most $`2(\beta k+d_g)`$. Thus the expected deficit in this account is $`O(\epsilon sk)+o(sk)`$.

The reserved units count exactly the $`z_g`$ of [the unpaid estimate](activation.md#4-unpaid-occurrences-beside-a-weak-field). By its inequality (2), in expectation they pay for the unpaid candidate slots counted by $`c_R(H)`$ up to $`O(\epsilon sk+tk/\epsilon)+o(sk)`$. All paid ones are counted in $B'$. Restoring excluded positions to $`2n_R(H)+c_R(H)`$ costs at most nine each on $`O(\epsilon sk+tk/\epsilon)+o(sk)`$ omissions. This includes the ordinary gates already selected by the revealed choices. Here $`tk/\epsilon\le\epsilon^3 sk`$.

Sum (4) over the $m$ records and take expectations. The expected sum of $e$ is $o(sk)$ by the block estimate. The term $D'$ sums exactly to $`\ell_J(\bar H)`$. The right side before errors is $`2mw+4wW_J`$. Substituting $`wW_J\le u_J+O(\epsilon sk)`$ proves (3).

## 4. Two legal cuts in the same order

### The short final interval

Of the last $`\lfloor\epsilon s\rfloor`$ middle gates, the good positions number at least $`(2\epsilon-o(1))sk`$. Choose the map $R$ with more majorities there, breaking ties arbitrarily, and call the other $J$. At least $`(\epsilon-o(1))sk`$ positions have majority $R$. Gates with fewer than $k/4$ such positions in each argument contribute at most $`\epsilon sk/2`$. As there are at most $2k$ positions per gate, at least $t$ selectors with $`\eta=1/4`$ are available for large $k$. Use all earlier middle gates for $H$ in (3). Dropping the outside term and restoring the reserved and late intervals costs $`O(\epsilon sk)`$, giving

```math
2n_R+c_R\le2mw+4u_J+O(\epsilon sk)+o(sk). \qquad (5)
```

### A cut that can be much earlier

Set $`\gamma=\sqrt{\epsilon}`$. If the middle has fewer than $`3\gamma sk`$ good positions with majority $J$, take $`H'=\varnothing`$. Otherwise start at the right end of the middle and take the shortest suffix containing at least $`\gamma sk`$ such positions. It contains at most $`\gamma sk+2k`$ of them. Let $H'$ be the whole earlier middle interval. It contains at least $`2\gamma sk-2k`$ such positions, hence at least $`\gamma s-1`$ gates. In the suffix, gates with fewer than $`\gamma k/8`$ such positions in each argument contribute at most $`\gamma sk/4`$. There are therefore at least $t$ eligible selectors, with $`\eta=\gamma/8\gt4\epsilon`$. Both the selector supply and the number of possible ordinary gates exceed $t$ for fixed small $`\epsilon`$ and large $k$.

Apply (3) with the letters interchanged. This includes the empty case.

```math
2n_J(H') + c_J(H') + \ell_R(\overline{H'})
\le2mw+4u_R+O(\epsilon sk)+o(sk). \qquad (6)
```

The number of argument positions **outside** $H'$ can be large. The number of them that are nongood or have majority $J$ is at most $`O(\gamma sk+tk)+o(sk)`$, by the cut and the sizes of the reserved ends. On each remaining position let $j$ be the number of copies in $J$. Then $`j\le1`$ and $`2j\le3-j`$, the number of copies in $R$. Summing, and using the weak-name loss from Section 2, gives

```math
2n_J(\overline{H'})
\le n_R(\overline{H'})+O(\gamma sk)+o(sk)
\le \ell_R(\overline{H'})+c_R(\overline{H'})+O(\gamma sk)+o(sk). \qquad (7)
```

The first term on the right is already charged in (6). The second is part of the charge in (5). These counts are fixed by the print before either experiment. This is why changing the controls and injections between the experiments is legal. No selector in the second test needs to address a later gate.

### Adding the estimates

Combine (6) with (7), then add (5). Using $`c_R=c_R(H')+c_R(\overline{H'})`$ gives

```math
2(n_R+n_J) + c_R(H')+c_J(H')
\le4mw+4(u_R+u_J)+O(\gamma sk)+o(sk).
```

If the choice of $R$ or the cut case changes with size, take subsequences for each of the finitely many possibilities. Equation (2) now yields

```math
36sk+c_R(H')+c_J(H')
\le 20mw+O(\sqrt{\epsilon}\,sk)+o(sk). \qquad (8)
```

First let $k$ grow with the parameters fixed. Then take $`\epsilon`$ arbitrarily small. Since $w=k+O(1)$ and $N/L=2m/s+o(1)$ on the bounded subsequence, dropping the two nonnegative terms proves (1). At linear printed length this forces at least $(6/5-o(1))sk$ **constant slots in target names**, because the $4mw$ slots can receive at most $3L$ literals of any kind. Source truth positions contribute at most $12(s-3)$ copies.

There is also a necessary condition for approaching equality. Along a sequence with $`m/s\to9/5`$, the upper limit of $`(c_R(H')+c_J(H'))/(sk)`$ is $`O(\sqrt{\epsilon})`$ for the cut and threshold at each fixed small $`\epsilon`$. This condition has no content when $H'$ is empty. It does not by itself force a strict further gap.

## 5. Adverse order, scope and next decision

I authored the earlier results from [the literal transfer](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` through [the preceding length argument](../bit-packed-names/gap.md). I had considered missing late companions and further substitutions informally. Before new comparisons I predicted that the $18/5$ bound would survive on the six-edge family. The competing possibility was that with just one majority late, late positions could fill the spare names of early readers of the other orientation. My first test was to use different legal cuts while counting the same printed slots.

For example, give every good position of both arguments in the first half of the middle interval majority $J$ and every one in the last half majority $R$. No reordering of the choices of $J$ selectors lets them address the second half. Permuting the source wires does not entitle us to transport their majority labels. The layout assigns its literals by printed position. There is no symmetry premise on the layout. In (7) a late position with one $J$ copy has two $R$ copies. Both are needed. A copy in a nonweak name beside a weak one would escape the term $`\ell_R(\overline{H'})`$. This is exactly the case covered by the new $`c_R`$ term. The majority pattern exposes a failure of the simultaneous late-selector test. It does not supply a working projection.

The [three-copy construction](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` uses three copies of every argument bit and one of every truth bit, with a larger linear length. The present bound is a cost of printing both local maps while preserving a promise. Substitution into a target separator would give a source computation under the promise. An arbitrary separator on explicit descriptions need never print such maps. It can read source bits directly, reuse intermediate computations, form new bits and choose either answer on mixed cases. In particular the observation count need not survive replacing a literal by a computed function. No unrestricted separation or lower bound for that computation follows.

A next test is whether (4) can be tight on a positive fraction of records **in both experiments** when a record with two weak fields reads two distinct children with two nonweak names each. If the children supply $4w$ assigned slots, equality up to $o(w)$ in a block with $e=o(w)$ requires $2w+o(w)$ of those slots active. Can the same positions meet the opposite orientation's charges when the second cut includes their gates? A numerical check on the scope of this question is that (5) and (6) with no excluded mass or mixed slots still allow $mw/(sk)=9/5$ and $`n_R/(sk)=n_J/(sk)=3`$. Realizing these counts by correct maps, or excluding a neighbourhood of the boundary, remains open.

### Comparison with prior work

The direct dependencies are [the paired observation bound](../bit-packed-names/joint.md#3-joint-test-lemma) and [the partition for each completed injection](../bit-packed-names/packing.md#2-observations-on-a-completed-injection) at the preceding revision, with the [single-role restriction](../bit-promised-copies/roles.md#4-the-signed-estimate-only-on-a-single-role) at `191f8a425603db48e66d077b27dc1308cface816` and [the earlier filter estimate](../bit-two-copies/filter.md#statement) at `5ec85498ff1129683dca7d371d44de50a50c6653`. The new step is to use the gate as a whole in that partition and to recover the missing term at a different cut.

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) compare projection multiplicities for decision diagrams. [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concern exact search at constant locality. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives locality two and an endpoint correspondence with a quadratic width bound. These statements leave open this printed length question with a cap on each literal's use. No external search completeness claim is a premise. [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8) is a norm comparison for the inherited rectangle argument.

The comparison on 29 December 2026 UTC covered the program, historical and semantic indexes, the academic graph and primary sources on projection multiplicity, local endpoint reductions, paired observations and pattern matrices. The historical index was stale. S2AG computer science is dated 10 November 2026, arXiv updates through 25 December and Crossref-to-arXiv July 2026. The Bollig and Wegener [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) identifiers had no local citation neighbours. Sherstov's preprint and [journal](https://doi.org/10.1137/080733644) records had 14 and 11 incoming matches respectively, possibly overlapping, with no outgoing matches. The December citation neighbourhoods were unresolved. Public access was intermittent. The Lee statement was checked in the cached primary source. Missing links, editions and later work limit coverage. Priority remains open.

## 6. Verification and limits

Run `python3 -B replay.py` in this directory. [The replay](replay.py) runs [the local gate checks](activation.md#5-checks), tests the record and position counts, varies the order in the [ordered six-edge fixture](../bit-leading-length/six_check.py) from `0d67d8af482c7374ab8a398fc4af8a05fabf7211` and runs both Lean files under the checkout's Lean 4.19.0 toolchain.

* The 60,625 small row counts cover widths one through ten. Twenty attain equality with a mixed child. Of 3,630 counts with block excess, 846 would fail (4) without the allowance. There are 686 position counts over 64 placements, including the opposite-majority step of (7).
* For $s=2048$ and $t=4$ the circuit test gives every late middle gate majority $R$ and varies the spacing of $J$ tags in the first half, including no $J$ tags. Across 17 combinations of tags and placements it moves the original selectors and their arguments, changing all dependent wire references, and checks both arguments at every gate for legality. For each placement it evaluates all eight assignments of the three role flags at every label. The two proposal maps and every signed nonzero endpoint agree before and after moving the wires on all 136 arrays. On the 68 promised controls it also checks the full path and the first bit of the single answer. The tags and small dimensions test ordering only. This is a finite source check, without any presumption that these tags extend to a correct target or that this size witnesses the asymptotic estimates.
* [Balance.lean](Balance.lean) proves the split, row inequality from its enumerated alternatives, active-position count, minority comparison, directional arithmetic and cancellation with explicit errors. `Suffix.Balance.splitReaders` reports `propext`, `Classical.choice` and `Quot.sound`. The other five results report `propext` and `Quot.sound`. The [gate lemmas](Gate.lean) cover local maxima and the alternatives for two hits.

I also reran the pinned dependencies with `python3 -B ../bit-leading-length/six_check.py` and `python3 -B ../bit-packed-names/replay.py`. These are author checks. The inherited signed rectangle and concentration arguments, the matching and expectation steps, the ordered circuit family and the passage to asymptotic bounds are handwritten and require independent review.
