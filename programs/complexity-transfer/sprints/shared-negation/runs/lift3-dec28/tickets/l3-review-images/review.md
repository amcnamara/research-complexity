# Checking a positive span test on an interval of weights

**Both assertions and the cap implications are confirmed.** The proof uses the dimension of a space of attainable **images**. Even a prefix with many dependent permissions can have very few images satisfying the current equations. The rank estimate must be valid before any table at that prefix is used as a source.

I reviewed the six files of [`l3-dual-images`](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md) at `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f`. The default pin contains no parent result. The note applies its theorem to a complementary mask. I check the assigned Lift2 implication directly below by adding zero columns.

| Assertion | Verdict and scope |
|---|---|
| Interval | Confirmed for any fixed binary matrix $A$ of height $`m\le Cn`$ and width $n$, and fixed target $v$. One positive circuit of size $`n^4 2^{2g+O_{C,H}(\sqrt{\log_2 n})}`$ decides membership on the whole interval. |
| Full Lift2 decision | Confirmed on the supplied labelled family. At $`P=16v_0`$, $`\ell=\log_2 P`$, $`16\le g\le\ell`$, size $`P^4 2^{2g+O(\sqrt{\ell})}`$ suffices with at most $`\lceil\log_2(1+\lfloor P/g\rfloor)\rceil`$ NOTs. |
| Literal caps | Confirmed for each fixed $`b\gt4`$, including $`b=8`$. With $`L=\log_2\ell`$, the upper bound is $`K_b(P)\le\ell-L+O_b(1)`$ at every sufficiently large order. |

For the first assertion fix $`C,H\gt0`$. For all sufficiently large $n$ and integers $`1\le g\le H\log_2 n`$, $`0\le a\le n+1-g`$, the input consists solely of the $n$ positive permission bits. For every $`a\le |X|\lt a+g`$ the desired bit is $`[v\in\mathrm{span}_{\mathbb F_2}(A_X)]`$. The rank and nullity are unrestricted. Both assertions require zero error on both signs and allow arbitrary output off promise. Each circuit is deterministic nonuniform. Count every physical binary AND, binary OR and, where allowed, unary NOT once, including input complements and shared gates. Inputs, constants, wires, depth and fan-out are free.

## Independent test of the invariant

My [earlier check](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) covered the bounded-nullity method with tables of preimages, paired count guards and a different application. The frozen exposure also records prior window, selector and projection work. Here I tested rank extremes at the same weight, dependent prefixes, phantom target bits from different witnesses, the order of activation and the cost of querying linearly many right sides. I checked the compressed flags themselves in addition to the parent's exact-set replay.

Write $`W_i`$ for the span of the actually enabled columns through $i$, $p$ for their count and $s$ for the dimension of $`W_i`$ at the prefix under discussion. To distinguish the projection from the height constant I write $D$ for the random projection to $n$ rows. In one trial set

```math
 u=\lceil\log_2(n+2)\rceil,\quad f=\lceil\sqrt{40u}\rceil,\quad
 d=f+6,\quad q=g+d+f+6,\quad B=16u+1 .
```

There are $B$ auxiliary maps $`E_j`$ with $d$ columns and $n$ rows, and $B$ label maps $`H_l`$ with $q$ rows on pairs $`(Y,z)\in\mathbb F_2^{m+d}`$. All maps are linear. For fixed indices $`(i,r,j)`$ write

```math
 T_j(Y,z)=(DY+E_jz)_{[r]},\qquad
 U_i=W_i\times\mathbb F_2^d,\qquad
 F_j(R)=\{x\in U_i:T_jx=R_{[r]}\}.
```

Here $`[r]`$ selects the first $r$ coordinates. For a single mask I first assume the following simultaneous events.

1. At each prefix there is some $j$ for which $`T_j`$ at $`r=s`$ maps onto the first $s$ coordinates.
2. At every $`i,r,j`$ with $`s\le r+g-1`$, strictly more than half the label maps are injective on $`F_j(0)`$.

The second event makes the same good maps injective on each individual fibre by subtraction. The good voters can depend on the list $j$. The circuit has no indicator for either event.

### What the rows certify

The state indices $`(w,r)`$ are guesses of count and rank. An active state must satisfy

```math
 0\le r\le w\le p\lt w+g,\qquad
 s+w\le r+p,\qquad r\le s+d.                                      \qquad (1)
```

It stores zero and all $n$ unit names. For each name $R$, map pair $`j,l`$ and label $h$, record presence and the possible values zero and one of each coordinate in $`F_j(R)`$ with label $h$. The invariant is entrywise containment in these exact tables at **all** active states, with equality and activation at $`(p,s)`$. Initially use $`(0,0)`$ and all $`(0,z)`$ for each name. Inactive states emit zeros.

Require presence and at least one value per coordinate for a complete row. At a good old label map any complete row at a fixed right side is a singleton. Indeed every asserted value has a witness and all those witnesses have the same label in one fibre. This statement does not require that the witnesses arrived on the same branch. At a bad map, checking many coordinate flags can give a false hit.

For addition, pair complete rows, add labels and send each possible sign of the coordinate sum by the two binary parity products. OR contributions to equal output labels. For an individual output flag, witnesses for the two input flags **at that coordinate** can be added. This proves containment even through collisions. For the reverse direction, given exact tables and an onto auxiliary map, pick any preimage of the second name and subtract it from the desired sum point. Both input points then have all their flags. Iteration works even if names coincide after restriction. Start each request at the zero table, retaining the freedom to pick a kernel point.

A query for a fixed vector $V$ adds the names of the units in $DV$ to the zero name. At one complete label require all flags for $`(V,0)`$. Take the OR over labels, a strict majority over maps at each list, and finally the OR over lists. A positive vote at one list contains a good voter, so acceptance implies $`V\in W_i`$. At the true state membership gives the required point for an onto list, and hence a successful vote. This proves both the incoming column test and the terminal test. In particular it handles $`V=0`$.

### Induction through a new column

At each step require an active source and the [live destination count](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.md#live-counts). The allowed branches are as follows.

* Skip and copy. This works even on a permitted column as the old span embeds into the new one.
* Use the permission and increase $w$ alone. Require the incoming column query to succeed. Copying now preserves the equations on the same space.
* Use the permission and increase both indices. The column may be dependent. The next paragraph checks the change of equations.

In each case $`s+w\le r+p`$ is preserved. A skip increases $s$ by at most the increase of $p$. Keeping the rank on inclusion requires an actual dependence. Increasing both indices pays for one rank increment. Consequently $`s\le r+g-1`$ at each active source, as needed for its good voters.

Fix old list $k$, new list $j$, column $A_i$, binary $`\lambda`$ and replacement auxiliary value $c$. Write $`\Delta=(\lambda A_i,c)`$ and $`Q=\lambda DA_i+E_j c`$. Compute the table for $Q$ once from the old units for each old map. Add this shared table to the old table for each name $R$ separately. A complete row at a good old map with all old auxiliary zero flags is a point $`x=(Y,0)`$. The key equivalence on the old rows is

```math
 T_k x=Q_{[r]}+R_{[r]}
 \quad\Longleftrightarrow\quad T_j(x+\Delta)=R_{[r]} .
```

The old and new operators agree on zero auxiliary input, and subtraction is addition. Test row $`r+1`$, compute the new labels and send the requested presence or coordinate bit. For each destination bit, OR the choices within one old map, vote over old maps at fixed $k$, then OR over $k$. The equivalence proves containment for every receiving map, even a colliding one. Conversely any desired new point decomposes as $`x+\Delta`$ with $`Y\in W_{i-1}`$ since just one column was introduced. At a true predecessor an onto old list supplies that $x$ in the sum. Its good majority sends the desired bit.

[Combo.lean](Combo.lean) checks the query implications and this shared addition followed by a vote. It uses the [earlier row operations](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/Rows.lean) and [iteration over names](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/Transition.lean). The abstract reader must agree with its test on singleton rows. In the circuit, AND and XOR of two values are implemented by ORs of the corresponding sign products. Every use, including a test of a constant, is gated by completeness. Presence can be carried explicitly or represented by an extra constant coordinate with its own flag. There is no complementation of a permission.

### Why the new rank is safe

After OR of the allowed incoming contributions, require some incoming branch and **one list** with a present label for every name, at a fixed map. All incoming bits have just been bounded above without any assumption on the new labels. Thus every unit in the first $r$ coordinates is in the image of this one list, where $r$ now denotes the destination index. By linearity it covers all $`2^r`$ right sides. The domain has $`2^{s+d}`$ points, proving $`r\le s+d`$. [Cover.lean](Cover.lean) proves this guard and the converse for a true onto list.

At the true pair use skip on a zero bit, hold on a dependent permitted column and increment otherwise. This branch supplies every true flag. Other contributions remain contained. The onto event at the new true rank makes the guard pass. This closes the induction without using the new cap to justify the incoming votes. Finally OR the terminal queries over active states. Every success is genuine, and the true path supplies every required success.

## Implementing the indices with positive gates

The count guard uses $`[p\ge w]\land[\mathrm{tail}\ge a-w]`$, with the number of later permissions as the tail and nonpositive thresholds true. Take $`0\le w\le a+g-1`$. On the interval this gives $`p-g+1\le w\le p`$ and includes $p$. This covers $`a=0`$, $`a+g=n+1`$, and $`g=1`$.

Use residues modulo $`g+1`$. For a change $`e\in\{0,1\}`$, require a live destination $`w\ge e`$ and read the old slot of $`w-e`$. If the real permission is $b$, then $`e\le b`$. Both the old and the new live count trail their true counts by at most $`g-1`$. Thus an old live value $u'$ in that slot satisfies $`|u'-(w-e)|\le g`$, forcing equality by congruence. Gate any branch by actual source activation. [Live.lean](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/Live.lean) checks the reads and shows why shrinking this particular modulus can fail.

Use rank residues modulo $`g+d+2`$. Even before the new guard, all ranks arriving from old active states lie between $`s-g`$ and $`s+d+1`$ for new true rank $s$. This follows from (1) at the source, since both ranks change by at most one and neither decreases. The diameter is smaller than the modulus. Thus all contributions to one slot agree on both indices **before** their tables and rank flags are ORed. [Ranks.lean](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/Ranks.lean) checks the rank inequalities and separation.

Carry one flag per possible rank, copying or shifting the single set bit on each allowed branch. Only the added row needs variable coefficients. Select each sign of each coefficient of that row by OR over preceding rank flags giving the prescribed value. This includes the named right sides. The supports of $DV$ and $Q$ for the table additions use all $n$ rows and are fixed at wiring time. Units past the actual rank have zero restriction, which is safe by the addition proof. This detail avoids a general table lookup at an unknown rank. On a bad trial, multiple flags can light up. Every gate still computes a Boolean function and no correctness claim uses those flags.

## Probability and gate count

Choose the trial matrices independently with fair independent entries. Fix one promised mask before drawing. For each prefix and rank, $`D_{[r]}`$ on a basis of $`W_i`$ is a uniform $`r\times s`$ matrix. Indeed each output row prescribes $s$ independent linear evaluations. A loss greater than $f$ from the smaller dimension $z$ costs at most $`4\cdot 2^{-f^2}`$. Transpose to put $z$ rows first. If $`z\ge f`$, an $f$-space in the left kernel is killed with probability at most $`2^{-zf}`$ and there are at most $`4\cdot 2^{f(z-f)}`$ such spaces. Count ordered independent bases and use $`\prod_{i=1}^f(1-2^{-i})\ge 1/4`$ by bounding the factors after the first by one minus the sum of their deficits. If $`z\lt f`$ the loss is impossible.

Condition on all these rank estimates. At the true index the quotient to fill has dimension at most $f$. A given list misses surjectivity with probability at most $`2^{f-d}=1/64`$ by testing nonzero functionals. All fail at that prefix with probability at most $`2^{-6B}`$. Next condition on all the projection and list matrices. Wherever $`s\le r+g-1`$,

```math
 \dim F_j(0)\le s+d-\min(r,s)+f\le g-1+d+f=q-7 .
```

A uniform label map kills some nonzero vector there with probability at most $`2^{-7}`$. Even using $`2^{-6}`$, losing a strict good majority costs at most $`2^B(2^{-6})^{B/2}=2^{-2B}`$. These events refer to mathematical spaces fixed before drawing the labels. They include every eligible index, so no independence from an adaptively selected state is assumed. Union over prefixes, ranks and lists gives failure at most

```math
 2^{2u}\left(4\cdot2^{-40u}+2^{-6B}+B\,2^{-2B}\right)\le 2^{-16u}
```

for all sufficiently large $n$. With $`N=2n+1`$ independent trials the probability of any promised mask missing a correct majority is at most $`2^{n+N-8uN}\lt1`$. Hence one list of trials works for **both signs on every promised mask**. The draws are fixed before receiving the permissions.

I counted physical gates as follows. In the estimates below polynomial factors in $u$ can depend on $C,H$.

* All prefix and suffix thresholds use $`O(n^2)`$ binary gates by the positive unary count recurrence. The count guards fit the same price. There are $`O(n(g+1)(g+d+2))`$ state locations including the prefix axis. A location has a constant number of branch types, each with its unique predecessor slot. The rank flags and both signs of $`O(m+Bd+n)`$ row coefficients cost $`O_{C,H}(n^2)`$ gates per location.
* One table addition costs $`O_C(n2^{2q})`$. Each of $`2^{2q}`$ pairs has a single sum label and $`O_C(n)`$ coordinates to charge including completeness. Binary ORs cost at most the number of contributions. For each fixed choice of lists, old map, $`\lambda,c`$, build **one** correction with at most $n$ additions, then add it to each of $`n+1`$ names. Rebuilding it at each name would add a factor of $n$. Each membership query also uses at most $n$ additions per list and map.
* For one name and these choices, all old rows against all labels of each new map take $`O_C(B(q+1)n2^{2q})`$ gates. The equation and new labels use linear forms on signed coordinates. There is no third independent label loop. The unit test, initialization, masking and ORs fit these charges. A strict majority on $B$ votes uses a positive $`O(B^2)`$ threshold table per bit.
* There are $`2^d`$ choices of $c$. The list and map factors are polynomial in $u$. A whole trial thus costs $`O_{C,H}(n^3u^{O(1)}2^{d+2q})`$. Here $`d+2q=2g+5f+30`$ and $`\log_2 u=O(\sqrt{\log_2 n})`$. The $N$ trials and one $`O(n^2)`$ majority yield the stated fourth power and coefficient two.

## Separate implication for the full closures

Fix the [ordered split host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), labels, split trees, requests, matching, constants and first-core-vertex singleton charge before any circuit choices. At the star $z$ of vertex $i$ use the [column](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector)

```math
     c_i e_*+\sum_{e\ni i}e_{e,z_e},\qquad v=e_* .
```

There are $P$ columns and $`4v_0+1`$ rows. A coherent address word sums to $v$ because each edge coordinate occurs twice and the total charge is odd. Every superset still spans $v$. For a negative word the functional taking one on $`e_*`$ and the common table value on $`e_{e,z_e}`$ kills each allowed column by the local parity condition. It kills every subset too and takes one on $v$. So the raw span bit works on both full closures. The three external premises of the [lower comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) play no role in this upper bound.

For raw weight $x$ set $`k=\lfloor x/g\rfloor`$, $`D_0=1+\lfloor P/g\rfloor`$ and $`h=\lceil\log_2 D_0\rceil`$. Append $P$ **zero** columns. Enable the first $`P-gk`$ of them. The span stays fixed and the new weight is

```math
                   x+P-gk=P+(x\bmod g)\in [P,P+g).
```

This works from $`x=0`$ through $`x=P`$, including a singleton final block. Apply the interval assertion once at $`n=2P`$, $`a=P`$, $`C=H=1`$. It requires no rank promise on the padded matrix. [Padding.lean](Padding.lean) checks the count, span equality and implication given the interval decision, using the [shared selector](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-independent/Wires.lean).

For clarity, use all raw thresholds from a quadratic table. Pad the selector to $`2^h`$ leaves on the right. At each level a parent tests whether $k$ is at least its midpoint $j$ by $`[x\ge gj]`$, with out-of-range thresholds false. OR the products of parent indicators and tests. Since exactly one parent is live, this signal chooses the correct direction. Invert it **once** and AND the two directions with all parent indicators to get the children. At $t$ parents this costs $`t+(t-1)+1+2t=4t`$ gates. The unique leaf is $k$. For a zero column indexed from zero, the permitted leaves form an initial segment, so shared prefix ORs suffice. This [level count](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#recounting-the-shared-gates) charges $`4(2^h-1)`$ gates including $h$ inversions. All other gates are positive. The quadratic overhead and $`n=2P`$ preserve the full price in the table.

For fixed $`b\gt4`$ take $`c=\min(1,(b-4)/4)`$ and $`g=\lfloor c\ell\rfloor`$. Eventually $`16\le g\le\ell`$ and $`4+2c\lt b`$. The size is at most $`P^{4+2c+o(1)}\le P^b`$, with $`h=\ell-L+O_b(1)`$. At eight one can take $`g=\lfloor\ell\rfloor`$ for size $`P^{6+o(1)}`$. This leaves slack for the literal cap. At degree four the present price gives no such conclusion.

## Adverse cases and verification

[The compressed replay](flags.py) evaluates positive wires in parallel over all masks of two five-column matrices of height two. One family of tiny trials has three maps losing different lines, so the bad voter can change with the auxiliary list. The other has a completely collapsed voter and two injective voters. It includes every permitted interval down to width one and up to the whole six weights. These small parameters test the logic alone. No asymptotic error estimate is inferred from them.

* With two enabled zero columns, auxiliary dimension one and candidate rank two, the three lists have images on the first two rows spanned respectively by $`01,10,11`$. Each requested unit occurs somewhere. No single list covers both. Allowing a different list per name would retain rank two despite actual rank zero.
* With just $`11`$ enabled, the target $`01`$ is absent. A zero first projection row puts both $`00`$ and $`11`$ with auxiliary zero at the same collapsed label on the zero right side. The two coordinates of $`01`$ separately pass. Replacing only the final map vote by OR admitted 320 false positives across the replay.

There were 646,488 table comparisons, 130,590 strictly incomplete tables and 240,840 exact true-index comparisons. The guard removed 301 candidates exceeding the cap. All 2,610 positive and 958 negative decisions passed. The [parent's set replay](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/dynamic.py) separately checked 998,060 tables with 272 trials stopping when an onto assumption failed. Completed trials gave 6,995 hits and 6,829 misses. The [count replay](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.py) saw 4,880 aliases with modulus $g$ and none with $`g+1`$.

Run `python3 -B verify.py` in this directory with the adjacent math workspace. [The driver](verify.py) reads all dependencies from the designated revision and checks the six hashes against the published record. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero and fatal warnings. Of 42 axiom reports, 12 are new, 10 are from the parent and 20 from earlier helpers. Only subsets of `propext`, `Classical.choice` and `Quot.sound` appeared. This formal coverage is local. The identification of the operators and sign tests, assembly of the induction, probability bounds, physical gate totals and host parity argument are hand proofs.

## Scope and attribution

The [earlier packed proof](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md) tracked preimages under a nullity bound. The [reviewed prices](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) were fourth power for that positive test and fifth power for the full decision, each with coefficient 37 on the width. The present proof changes the states to images, certifies the rank on both sides, and shares a correction across names. The gain in the full decision also uses the removal of the nullity assumption, since padding with zeros can introduce linearly many dependencies.

[Kardeş, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) simulate general monotone functions with a polynomial exponent growing with the number of layers and obtain a fixed saving in NOTs. [SparseWindow, `exists_sparseBand`](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.html) uses a distance condition near an endpoint. Here the interval may be central, with one fixed binary span problem. [Babai, Gál and Wigderson, journal manuscript, Theorem 1.1](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GAL/SPAN/COMBINATORICA/final.pdf#page=3) give a full-domain separation between linear-size binary span programs and polynomial-size monotone circuits. The weight promise matters.

After the freeze I checked program and historical records, lexical and semantic searches for span tests, positive circuits, slices and weight intervals, and the offline academic graph. The local history and some vectors were stale. I checked both citation directions for Kardeş under the preprint and DOI, for both Babai–Gál–Wigderson editions and for [Beimel and Nir on multislices](https://eccc.weizmann.ac.il/report/2026/213/). The last comparison is limited to the indexed abstract. Coverage includes S2AG CS of 10 November 2026 with citing years from 2020, the arXiv update through 25 December, July Crossref-to-arXiv data and partial OpenAlex updates of 26 December. Backward references, very recent work and differences between conference and journal versions remain incompletely covered. Priority is open.

The verdict is confined to the assigned interval, application and upper caps. It does not settle the degree-four endpoint, supply a lower bound, or extend to arbitrary monotone predicates.
