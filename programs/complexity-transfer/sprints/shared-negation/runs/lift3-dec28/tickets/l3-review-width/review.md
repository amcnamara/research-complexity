# One factor exponential in the interval width

**Confirmed separately** for the positive interval test, its direct Lift2 application, the fixed polynomial caps and the bound for every inversion budget. The last assertion requires a size calculation at widths beyond logarithmic. I give that calculation with the width left variable throughout.

I pinned the [parent record](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-dual-images.json) and all seventeen files of [`l3-dual-images`](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/result.md) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. The earlier [image review](https://github.com/amcnamara/research-complexity/blob/ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-images/review.md) concerned the slower construction with coefficient two on the width. I knew that proof, the rank guards and the shared selector when I froze this test. The six files from its parent pin are byte-identical here. The two changes under review both concern labels. Accelerating only addition or only delivery would still leave a pair of independent loops over the labels.

| Claim | Verdict |
|---|---|
| Fixed binary $`m\times n`$ matrix with $`m\le Cn`$, fixed mark, $`1\le g\le H\log_2 n`$ | Confirmed at $`n^4 2^{g+O_{C,H}(\sqrt{\log_2 n})}`$ binary AND and OR gates, for arbitrary enabled nullity. |
| Full Lift2, $`16\le g\le\ell`$ | Confirmed at $`P^4 2^{g+O(\sqrt{\ell})}`$ total gates and at most $`\lceil\log_2(1+\lfloor P/g\rfloor)\rceil`$ NOTs. |
| Literal size $`P^b`$, each fixed $`b\gt4`$ | Confirmed $`K_b(P)\le\ell-L+O_b(1)`$, including $`b=8`$. |
| Every integer $`k\ge0`$ | Confirmed $`\log_2(2C_k(P)+1)\le4\ell+w+O(\sqrt{\ell}+\log_2(1+w))`$, where $`w=1+\lfloor P/2^k\rfloor`$, with an absolute constant. |

All claims are for every sufficiently large order. In the first row $`C,H\gt0`$ are fixed. The sole inputs are positive permissions for the columns in $X$. For each integer $`0\le a\le n+1-g`$ one circuit must decide $`[v\in\mathrm{span}_{\mathbb F_2}(A_X)]`$ for all $`a\le |X|\lt a+g`$. In the other rows $`P=16v_0`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Circuits are deterministic nonuniform, exact on both signs and unrestricted in the gap. Count physical binary AND, binary OR and permitted unary NOT gates once, including all complements and shared producers. Inputs, constants, wires, depth and fan-out are free.

## What changes in the rank induction

For the [prefix data](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#invariant-before-compression) let $`W_i`$ be the image span of the actually enabled first $i$ columns, with true dimension $s$ and enabled count $p$. Write $D$ for the random projection to $n$ rows, $`E_j`$ for a list of $d$ auxiliary columns of that height and $`H_l`$ for a linear label with $q$ bits on $`(Y,z)`$, where $`Y\in W_i`$ and $`z\in\mathbb F_2^d`$. In one trial use $B$ lists and $B$ label maps. Set

```math
 \begin{aligned}
 u&=\lceil\log_2(n+2)\rceil,\qquad f=\lceil\sqrt{40u}\rceil,\qquad d=f+6,\qquad B=16u+1,\\[0pt]
 q_0&=g+d+f+6,\qquad q=q_0+\lceil\log_2(4q_0)\rceil .
 \end{aligned}
```

At count guess $t$ and rank guess $r$ the mathematical fibre for name $R$ and list $j$ is

```math
 F_j(R)=\{(Y,z)\in W_i\times\mathbb F_2^d:(DY+E_j z)_{[r]}=R_{[r]}\}.
```

Store zero and all $n$ unit names, with $`[r]`$ denoting restriction to the first $r$ rows. A cell records presence and both possible signs of each coordinate at one label. A complete cell is present with some sign per coordinate. A map is good at this index and list if injective on $`F_j(0)`$, hence on each fibre by subtraction.

The [faster proof](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/fast.md#guarantees-for-the-faster-circuit) requires the following invariant.

1. Every active state satisfies $`0\le r\le t\le p\lt t+g`$, $`s+t\le r+p`$ and $`r\le s+d`$.
2. At each **good** map its bits are bounded above by those of the actual fibre at that label. A complete cell therefore identifies a single genuine point. Bad maps may contain arbitrary bits.
3. The true pair $`(p,s)`$ is active and has equality in the second condition at all its good maps.

Initially use $`(0,0)`$ with all $`(0,z)`$. For now assume an onto list at every true rank and a strict majority of good maps for each list whenever $`s\le r+g-1`$. The proof below also specifies a common routing event. None of these conditions is a circuit input.

## Checking the two fast operations

### Addition via projections

At an old good map discard incomplete rows. For each coordinate separately, use the possible pairs of label and coordinate bit as a set of words of length $`h=q+1`$. For presence use the labels alone with $`h=q`$. These sets are contained in linear projections of the respective fibres. Let $S,T$ be the two sets for one addition.

For each binary linear form $u'$ record both possible values it takes on $S$ and on $T$ by ORs. Use binary parity products on these flags to obtain the possible values on $`S+T`$. For a word $x$ AND over all forms the flag for $`u'\cdot x`$. All queried bits and all indices of the forms are wiring constants.

The result can strictly enlarge a sparse sum. For example, summing $`\{00,01,10\}`$ with $`\{00\}`$ gives all four words after the test. If either input is empty the zero form rejects everything. Otherwise the result is exactly the affine hull of the sum. A point outside the hull is separated by a form constant on that hull. A nonconstant binary form on the sum already takes both values. This proves containment because the projected sum fibre is affine and contains the actual sum. For exact input at an onto list, every point in the sum fibre splits by choosing a preimage of the second name and subtracting it. The result is then exact after projection.

This argument applies to each intermediate sum separately. Different forms and coordinates can have different witnesses. At a good label the common full fibre and injectivity identify the same pair whenever a complete row is read. On the true path no required bit of an onto list is lost by the completeness filter. [Affine.lean](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/Affine.lean) checks the separation and subtraction implications.

I verified both shared Boolean recursions in [Transform.lean](Transform.lean). The forward transform on $`(u',c)`$ and sign $b$ ORs sign $b$ from the zero slice and sign $`b+c`$ from the one slice. Conversely, to compute all output words ending in bit $c$, conjoin the entries at $`((u',0),b)`$ and $`((u',1),b+c)`$ before recursing. The reverse boundary reads the zero sign. In either direction the gate count satisfies

```math
 T(0)=0,\qquad T(h)=2T(h-1)+2\cdot2^h=2h\,2^h\quad(h\ge1).
```

There are two forward calls, one reverse and at most six gates per form in between. No variable parity gate or input complement is used. The whole table addition costs $`O_C(n(q+1)2^q)`$ including the completeness tests.

### Delivery with a change of label

Fix one rank increment at column $A_i$. Fix the old list, destination list $j$, name $R$, choice of bit $`\lambda`$, new auxiliary value $c$ and a good old and good new map $`H,H'`$. The [correction](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#the-common-correction-for-a-rank-increment) is $`Q=\lambda DA_i+E_jc`$. Obtain it by adding its fixed unit names to zero, then add the table for $R$. Require a complete old cell with all old auxiliary zero flags. Replace $`x=(Y,0)`$ by $`x+\delta`$ with $`\delta=(\lambda A_i,c)`$. The first $r$ equations of the new fibre hold since the old right side is $`R+Q`$. Check equation $`r+1`$ before routing.

Any two survivors differ in

```math
 J_{i,r}=\{(Y,0):Y\in W_{i-1},\ (DY)_{[r+1]}=0\}.
```

The extra row holds in the difference because the name and shift are fixed. This space is contained in both homogeneous fibres. It depends on the actual prefix, the old rank index and $D$, independent of the lists, name, shift and surviving subset. It would be unsafe to invoke this difference argument on a union over shifts.

For invertible binary $`q\times q`$ matrices $U,V$, start at $`UH x`$, carry the value flags of $`x+\delta`$ and both signs of the key $`VH'(x+\delta)`$. At stage $h$ write key digit $h$ in place of the old digit. A field goes to each of the two possible next addresses gated by presence and the corresponding digit flag. OR the two possible parents at each output cell. The endpoint permutations are fixed wires. After $h$ moves, the address consists of the first $h$ new digits and the remaining old digits.

[Stage.lean](Stage.lean) proves the wire semantics by induction. In principle the presence, sign and payload inputs to an AND can have different witnesses. If distinct survivors have distinct current addresses, the sign and payload witnesses must coincide. Thus each step gives exactly the direct deposit of the original records at the next addresses. This holds for *any subset* of the filtered branch. It requires no simultaneous routing across names. Computing the carried key takes $`O_C(qn)`$ gates per cell. Each of $q$ stages costs $`O_C(n+q)`$ per cell. Even at the largest width used below, $`q=O(n)`$. The route therefore costs $`O_C(n(q+1)2^q)`$.

## The induction with unreliable maps

For each eligible pair of good endpoint maps assume a strict majority of the $B$ basis pairs separate $`J_{i,r}`$ at every stage. The routing vote for each bit on this branch then gives exactly direct delivery of its survivors. OR these votes over $`\lambda,c`$, vote per bit over old maps at each old list, then OR across old lists. The upper bound follows since any accepting majority contains a good voter. For the true increment, any new point decomposes as an old image plus a multiple of the new column, with the new auxiliary part fixed. An onto old list supplies its old point with zero auxiliary part to every good old map. Each sends it to each good destination map. No condition on a bad destination is used. [Signals.lean](Signals.lean) checks these nested votes starting with branch correctness on the successful basis choices.

Here are the remaining dependencies of the induction.

* To query $V$, add the units of $DV$ to zero and test a complete row against $`(V,0)`$. OR over labels, vote over maps within each list and OR across lists. At an active state this implies membership by a good map. At the true state membership suffices by an onto list. This covers an arriving column, the terminal target and the zero target.
* Skip keeps both indices. Using a permitted column increases $t$ by one. Keeping the rank then requires the incoming membership test, hence actual dependence. Increasing the rank requires no independence test. Copying in the first two cases is safe at a good destination because the old zero fibre is contained in the new one for unchanged row count. A true-path copy occurs only if the span stays fixed.
* Require the [count guard](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.md#live-counts) $`[p\ge t]\land[\mathrm{tail}\ge a-t]`$. It gives $`0\le p-t\lt g`$ and permits the true count. Every allowed branch maintains $`s+t\le r+p`$ at its destination. A skip increases true rank by at most the permission bit. A hold certifies dependence. An increment pays for the largest possible rank increase. Thus $`s\le r+g-1`$ **before** testing any upper rank bound, so the good-map majority already applies to every incoming candidate.
* Require some allowed branch. After OR of incoming bits at one candidate, for each list and each name vote over maps on the existence of a present label. Require all these votes at one common list. Each successful vote supplies a genuine point from some good map. The list spans all restricted units, so its domain of dimension $`s+d`$ gives $`r\le s+d`$. Conversely at the true state an onto list passes by equality at the good maps. This explains why the earlier test on a single fixed map is insufficient under the new invariant. [Signals.lean](Signals.lean) and [Coverage.lean](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/Coverage.lean) check the two implications used here.
* Mask every outgoing bit by activation. At every prefix the true pair survives by skipping a disabled input, holding on a dependence and incrementing otherwise. Extra branches cannot spoil equality since they are contained in the same exact table at every good map. OR the terminal queries at active states. This proves both signs, including inputs with zero or repeated columns.

The [physical packing](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#pack-the-rank-axis-without-circularity) retains count residues modulo $`g+1`$ and rank residues modulo $`g+d+2`$. At a live destination, a count after a legal update differs from the intended count by at most $g$ before the residue check. Congruence forces equality. At the new prefix all candidate ranks coming from active sources lie in $`[s-g,s+d+1]`$ even before activation. Two such ranks in one residue are equal. These facts follow from the preceding active bounds and increments of zero or one. They prevent a circular use of the rank guard. Carry the exact rank as one flag per possible value, copying or shifting these flags along the allowed branches. Select both signs of each new row coefficient by OR over the old rank flags with the required constant value. Full unit decompositions are fixed before any mask is read, including units restricting to zero. [Live.lean](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/Live.lean) and [Ranks.lean](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/Ranks.lean) check the index arithmetic.

## Simultaneous events for one fixed mask

I checked the failure estimate with no restriction $`g=O(\log n)`$. The projection, lists and label maps have independent uniform binary entries.

1. For every $i,r$, the projection restricted to a basis of $`W_i`$ on the first $r$ coordinates is a uniform $`r\times s`$ rectangle. Loss greater than $f$ from the smaller dimension $z$ costs at most $`4\cdot2^{-f^2}`$. Transpose to $z$ rows. For $`z\ge f`$, at most $`4\cdot 2^{f(z-f)}`$ subspaces of dimension $f$ could lie in the left kernel, each at probability at most $`2^{-zf}`$. The count follows by dividing the number of ordered independent tuples by the number of bases in a fixed space, using $`\prod_{i=1}^f(1-2^{-i})\ge1/4`$. For $`z\lt f`$ the event is impossible.
2. After a successful projection the true-rank quotient has dimension at most $f$. By testing its nonzero functionals, one list fails with probability at most $`2^{f-d}=1/64`$, so all fail with probability at most $`2^{-6B}`$ at a prefix.
3. Fix the projection and lists. Wherever $`s\le r+g-1`$, the dimension of $`F_j(0)`$ is at most $`s+d-\min(r,s)+f\le q_0-7`$. A map misses injectivity there with probability at most $`2^{q_0-7-q}`$ by a union over nonzero differences. The probability of losing a good majority is at most $`2^B(2^{-6})^{B/2}=2^{-2B}`$.
4. Now fix those maps. Draw $B$ independent pairs $`(U,V)`$, each component independently uniform invertible, **including when the label maps coincide**. A fixed nonzero difference in $`J_{i,r}`$ has two nonzero endpoint images. Each rotated image is uniform nonzero by transitivity, and the rotations are independent. At step $h$ disappearance of the mixed address difference costs at most

```math
 \frac{(2^h-1)(2^{q-h}-1)}{(2^q-1)^2}\le 2^{-q}.
```

For the inequality multiply one numerator factor by $`2^{q-h}`$ and the other by $`2^h`$. Both resulting factors are at most $`2^q-1`$. Including all steps and all nonzero differences costs at most $`q2^{q_0-7-q}\le1/256`$, using $`q\le2q_0`$ and $`2^{q-q_0}\ge4q_0`$. [Budget.lean](Budget.lean) proves the integer inequalities. Losing a majority costs at most $`2^{-2B}`$ again.

For the final event one pair of maps and one prefix and rank index determine the test on the entire difference space. This includes all relevant lists, names, auxiliary values and possible previously computed subsets. Sharing the basis pairs over these uses therefore needs no independence between uses. The union bound is

```math
 2^{2u}\left(4\cdot 2^{-40u}+2^{-6B}+(B+B^2)2^{-2B}\right)\le 2^{-16u}
```

for sufficiently large $n$. Even a bad trial defines a Boolean circuit. With $`N=2n+1`$ independent trials, a union over masks and subsets of failed trials bounds the probability of any required error by $`2^{n+N-8uN}\lt1`$. Fix one successful choice of all gates. This argument requires no advice at evaluation time.

## Uniform count before restricting the width

Keep $`1\le g\le n+1`$ and $`0\le a\le n+1-g`$. The following accounting uses a fixed polynomial in $`u+g`$ independent of the width and interval location.

* There are $`O(n(g+1)(g+d+2))`$ locations across the prefix axis. The prefix and suffix thresholds use $`O(n^2)`$ gates by unary counting with binary AND and OR. Computing both signs of all $`O(m+Bd+n)`$ row entries including named targets costs $`O_C(n^2)`$ gates per location by the rank flags. Each location has a constant number of branch types with unique source slots.
* Fix lists, maps and $`\lambda,c`$. One common correction uses at most $n$ table additions. Adding it to each name costs another $`n+1`$ additions. Routing once per name and choice of bases has the same order of cost. The correction is shared before this loop. One vector query needs at most $n$ additions per map and list. This accounts for $`O_C(n^2(q+1)2^q)`$ operations per location and these fixed choices.
* There are $`2^d`$ choices of $c$. The list, map and basis counts are polynomial in $u$. Pay for ORs over contributions by the number of inputs and each strict majority on $B$ bits by a quadratic positive threshold table. Initialization, coverage and the terminal OR fit these charges. There is no iteration over a pair of arbitrary labels in either fast operation.

Including $N$ trials and an $`O(n^2)`$ final majority, the cost is bounded by

```math
          O_C\!\left(n^4(u+g)^{c_0} 2^{q+d}\right),
          \qquad q+d=g+3f+18+\lceil\log_2(4q_0)\rceil ,
```

where $`c_0`$ is an absolute constant. At $`g\le H\log_2 n`$ all factors beyond $`n^4 2^g`$ are absorbed by $`2^{O_{C,H}(\sqrt{\log_2 n})}`$. At arbitrary widths the extra logarithm of the price is $`O_C(\sqrt u+\log_2(1+g))`$ since $`u+g\le u(1+g)`$. The physical charge for moving the key is included in both cases.

## Separate full decision and cap checks

Fix the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) including all labels, split trees, requests, matching, constants and first-core singleton charge before circuit choice. The [port column](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) for star $z$ at vertex $i$ is $`c_i e_*+\sum_{e\ni i} e_{e,z_e}`$ with mark $`e_*`$. There are $`4v_0+1`$ rows. In a coherent binary row each edge term appears twice and the charges sum to one, so every superset spans the mark. For a negative word the functional given by the common two-entry edge tables and one on the mark kills all permitted columns by the vertex parity tests. Every subset misses the mark.

At raw weight $x$, use $`D_g=1+\lfloor P/g\rfloor`$ leaves padded on the right to the next power of two. Select $`j=\lfloor x/g\rfloor`$ by raw weight thresholds. At each level form the OR of the right moves, each gated by its parent and threshold. There is one live parent. Invert that OR once, then use the two directions and the parent flags for the children. With $t$ parents the count is at most $`t+(t-1)+1+2t=4t`$. Use false for thresholds beyond $P$. [Wires.lean](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-independent/Wires.lean) checks single-leaf selection.

Enable the first $`P-gj`$ of $P$ extra zero columns by shared prefix ORs of the leaf signals. This keeps the mark question unchanged at weight $`P+(x\bmod g)`$, including $`x=P`$. All thresholds and selection cost $`O(P^2)`$ with $`\lceil\log_2 D_g\rceil`$ NOTs. [The direct call](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/transfer.md#direct-transfer) uses $`n=2P`$, $`a=P`$ and the fixed height constant one. A single circuit now handles both full closures.

For $`16\le g\le\ell`$ take $`H=1`$. This gives the stated total size $`P^4 2^{g+O(\sqrt\ell)}`$. At maximum integer width this is $`P^{5+o(1)}`$, strictly within the literal eighth power eventually. For each $`b\gt4`$ set $`c=\min(1,(b-4)/2)`$ and $`g=\lfloor c\ell\rfloor`$. Then $`4+c\lt b`$, $`16\le g\le\ell`$ eventually, and $`\lceil\log_2 D_g\rceil=\ell-L+O_b(1)`$. This proves the fixed-degree upper claim with strict slack.

For [arbitrary budget](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/transfer.md#consequence-at-every-budget) substitute $`g=w=1+\lfloor P/2^k\rfloor`$ in the **uniform count**. We have $`P\lt 2^k w`$, hence $`D_w\le 2^k`$ even at divisibility. Use only $`\lceil\log_2 D_w\rceil`$ levels, avoiding any cost depending on excess budget. At zero budget $`w=P+1`$ gives one interval $`[P,2P]`$ and zero inversions. For $`2^k\gt P`$ one weight suffices. [Budget.lean](Budget.lean) checks these endpoints and the budget inequality.

The interval at $`n=2P`$ is legal throughout. We have $`u=\ell+O(1)`$ and $`D_w\le P+1`$. The selector is absorbed by the fourth power. Taking the logarithm after doubling the size bound and adding one costs only a further absolute constant. Thus for the minimum $`C_k(P)`$ on this family,

```math
 \log_2(2C_k(P)+1)\le 4\ell+w+O(\sqrt\ell+\log_2(1+w)).
```

No choice of a logarithmic-width constant depending on $k$ was needed. The height constant, polynomial exponent, probability estimates and order threshold here are absolute.

## Replay and boundaries

[Independent code](signals.py) carries a sign or presence field as a bit set over four addresses. It implements both affine recursions, moves the key and data through two successive digit changes, votes on branch outputs and then over old maps, and uses the modified guard. It runs with explicit count and rank indices. The tiny cases use three fixed changes of basis. The first projected row leaves at most one nonzero real difference, and only one of the three old changes sends a fixed nonzero key difference to the low digit alone. The intermediate step is therefore safe for a majority at good endpoints. This tests the logic independently of the asymptotic sampling proof.

* All 65,536 pairs of supports on three bits agreed with closure under ternary addition. In 16,928 pairs this strictly enlarged the sum. A separate regression checks the zero-prefix fibre, including the offset of four addresses between value planes.
* Use old addresses $`00,01`$ and target addresses $`00,10`$ for the two points $`0,2`$. With unchanged bases and low digit first they meet at $`00`$. The second move sends both signs of the distinguishing coordinate to both addresses. The voted route is exact. A separate guard check injects arbitrary flags at a single unreliable map. That map passes on its own while the required vote rejects.
* Three four-column examples with zeros, duplicates and different last extensions covered all masks in every one- and two-weight interval. All 366 positive and 186 negative outcomes passed. Of 39,090 reliable table comparisons, 2,898 were strict underfills and all 22,915 true-path tables were exact. Another 1,449 comparisons at unreliable maps differed from truth. No proof relies on those tables being faithful.

Run `python3 -B verify.py` here in the checkout with the adjacent math workspace. [The driver](verify.py) checks the published hashes and reads all dependencies from the pinned revision. The six parent replays passed, including 7,480 exact destinations in [the vote test](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/votes.py), the [three-bit transform and collision counts](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/transform.py) and 267,766 [selector paths](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/masks.py). The preimage and image baselines stopped 12 and 272 cases respectively when their onto premises failed. Those cases were excluded from completed answers. These finite checks do not establish rates of failure for the asymptotic construction.

Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed at trust zero with fatal warnings. Of 49 axiom reports, 17 are new, 16 from the parent and 16 from [Rows.lean](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/Rows.lean) and the selector. The reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. The identification of projections, branch semantics, assembly of the induction, probability estimates apart from the indicated arithmetic, total wiring costs and host argument remain hand proofs.

## Prior work and scope

[The concurrent independent-mask proof](https://github.com/amcnamara/research-complexity/blob/e2488cde874f5f95b55186d63201a9a51e646cd2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/labels.md) also uses affine addition and digit routing, with temporary extra projections. Count the common ideas once. The present proof works with image fibres, rotates the existing labels and keeps guarantees only at reliable destinations. [The earlier all-budget calculation](https://github.com/amcnamara/research-complexity/blob/2cd77b35735d073d26a4baed67292c2fa33af270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-060129-all-budgets.md) changes dimensions. The bound here retains $`2P`$ columns and accounts for the coefficient on $w$ directly.

[Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give an exponent growing with the width for general monotone functions and a fixed saving in negations. The span hypothesis is material. [Cavalar et al. v2, Theorem 2](https://arxiv.org/pdf/2507.16105v2#page=2) give an exponential monotone lower bound in a positive power of the length for odd factor on the full cube. Odd factor asks whether the all-ones vector is in the span of enabled binary incidence columns. A polynomial bound for logarithmic windows is compatible with that lower bound.

After the freeze I searched program and historical records lexically and semantically for affine routing, positive addition, monotone span programs and weight intervals. The historical graph and some vectors were stale. I checked both citation directions for the two preprints under arXiv and DOI identifiers, using S2AG CS of 10 November 2026, the arXiv supplement through 25 December, July Crossref data and partial OpenAlex updates of 26 December. S2AG omits earlier citing years before 2020 and did not resolve Kardeş. Conference versions and recent citations were incompletely covered. Priority remains open.

This verdict covers the assigned upper assertions. It gives no degree-four endpoint or independent lower bound. The [lower comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) separately retains induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. The other placement and further claims in the parent record are outside this review.
