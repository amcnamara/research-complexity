# Finding three records before bounding the use of any bit

**Intermediate result for lift.** Consider an arbitrary fixed literal layout of linear printed length on the [ordered three-input pair](../bit-two-child-charge/charge.md#1-physical-cost-and-guarantee) at `c8b5402f3116b5c216dd0666f8b8ca274366ee53`. Copies of either sign can occur arbitrarily often. Require legality, validity and the correct first bit on **every** target answer for each source that is a six-edge path from zero and one isolated label. The layout can depend on the size.

Write $`s=2^k`$ for source wires, $m$ for target label width, $`w=\lceil\log_2 m\rceil`$, $K=sk$, $L=(s-3)(2k+4)$ and $N=2m(2w+4)$. Let $U$ count all literal occurrences across both maps including the truth entries. Constants cost space in $N$. Work along a subsequence with $N=O(L)$, so $m=O(s)$, $`w\le2k`$ eventually and $`U\le A K`$ for a fixed $`A\ge1`$.

**Claim.** All but $o(K)$ source argument positions occur in names in at least three distinct records. In particular $`U\ge3L-o(L)`$. If $`U\le3L+o(L)`$ then all but $o(K)$ source argument positions have exactly three occurrences, in names in three distinct records. The **total number of literal slots** outside these triples, including all source truth occurrences, is $o(K)$. We do not claim that only $o(s)$ records contain such slots.

## 1. A large pool and a smaller table

Use the [prior circuit](../bit-leading-length/records.md#realizing-the-test-in-ordered-pairs) and [six-edge switch](../bit-leading-length/six.md#wiring) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`. In their direct application the per-position cap controlled how many records a chosen set of controls touched. A layout with a global budget could concentrate on precisely that set. We separate the pool width from the number of controls.

Fix a sufficiently small dyadic fraction $`\rho\gt0`$, $`b=\rho s`$ and $`B=\lceil A/\rho\rceil`$. Fix a much smaller positive dyadic fraction $`\tau\le\rho/(1000(B+1))`$ and put $`t=\tau s`$. The sizes $b$ and $t$ are integral powers of two for large $k$. Reserve the first $256b$ wires and last $16t$. Set wire $b$ to zero and wires $`b+2^j`$ to one for $`0\le j\lt\log_2 b`$. A control gate in $[2b,130b)$ can supply one programmed bit by copying its first argument and using name $b$ or $`b+2^j`$. Only one source position changes. Its other argument is fixed to $b$.

Choose $6t$ such positions, one per distinct gate, avoiding any $t$ specified **target name fields**. Require at most one distinct chosen control per field in either list, allowing a single control to occur repeatedly there. Each chosen position is used at most $B$ times counting both signs and all slots. Here is a greedy proof.

* The pool has $`128b\log_2 b\ge64bk`$ positions eventually. At most $`AK/B\le bk`$ positions have use more than $B$.
* The forbidden fields rule out at most $tw$ positions. Selecting a position rules out at most $k+Bw$ more by the gate and field conditions. Thus $6t$ selections are possible since $`tw+6t(k+Bw)\lt63bk`$.
* At most $6Bt$ target records contain chosen controls, including copies in truth slots. Each record contains only $2w+4$ slots. Excluding every source position touching those records loses $O(Btk)$ distinct positions even if some positions have very high use.

The table has **$t$** entries at $[192b,192b+t)$, aligned because $t$ divides $b$. Its $3t$ data controls come from the pool. The fixed role decoder and preparation of the two multiplexed terms per entry fit between the pool and this block, using $5t+O(1)$ gates. The final ORs occupy the block. The other $3t$ controls supply a two-bit role and one comparison bit for each selector. The unchanged suffix compares only at the input label's role and conjoins the enabled comparisons. The construction has the same three conjunctions and [four path cases](../bit-leading-length/six.md#three-tests-on-eight-labels). Code $11$ can disable a selector. All wire references point backwards.

Every ordinary middle gate takes XOR of two table addresses with freely assignable low $`\ell=\log_2 t`$ positions. A selector copies an earlier ordinary gate. When varying one argument of that gate and holding the other at address $z$, offset the requested bit by the table bit at $z$ of the chosen role. Only the selected address is now being tested. Other fixed gates can be given correct demands. The assignments to the control positions depend on the table, roles and demands, independently of all reopened bits.

## 2. The two-record test needs a support bound

Suppose at least $`\delta K`$ argument positions have at most two records of occurrence along a subsequence for fixed $`\delta\gt0`$. Take $`\rho`$ sufficiently small compared with $`\delta`$, and then $`\tau`$ sufficiently small compared with $`\delta,\rho,1/B`$. Use the last $t$ middle gates as selectors. Discard from the failing positions the reserved ends, selectors, high bits and any position touching a target truth slot or a record with a control. The loss is

```math
O(bk+tk+(k-\ell)s+m+Btk).
```

Here $`k-\ell`$ is fixed, and only $8m$ target truth slots exist. At least $`\delta K/2`$ positions survive for large $k$. Gates with fewer than $`\delta k/8`$ surviving positions on each argument together contribute at most $`\delta K/4`$. Thus at least $t$ gates each have a linear number in a single argument, and we can select each of $t$ such gates once. No selector **name** needs a use bound for this step. Its value is fixed throughout the resulting experiment.

Apply [the promised two-record test](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) with no erasures. For clarity, the [partition and joint tests](../bit-leading-length/records.md#a-common-partition) there use sets of records, independent of the number of repetitions in one field. A position in a designated record has one of three presence patterns, first name only, second only or both. After retaining common patterns, every varying designated name contains every grid bit of the word, so it is injective even with repeated or complemented copies. The thinning uses at most two records per position and $O(k)$ **distinct** positions per record. Control-free designated tests give the same small collection before the roles are set. The other records give one-sided conditions on the grid after fixing demands. Pins on at most nine original records still cost $O(k)$ cells. The [single-role soundness argument](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) only uses hits and errors confined to one role. It contradicts the existence of these words.

Therefore only $o(K)$ positions have at most two records. Deleting also positions touching truth entries gives the assertion for occurrences in names. In particular $`4mw\ge6K-o(K)`$, so $`m\ge s`$ and $w=k+O(1)$ eventually.

## 3. Deficit and surplus

Call a source argument position good when it has exactly three occurrences, all in names in different records. Let $P$ count good positions. Among the other argument positions, all but $o(K)$ have at least four literal uses. Write $D=2K-P$, including the $6k$ difference between $2K$ and the actual argument count. Then

```math
U\ge3P+4D-o(K)=6K+D-o(K).
```

This proves the aggregate claim because $3L=6K+o(K)$. In particular under the requested budget $D=o(K)$ and $U-3P=o(K)$. One exceptional position could still have copies throughout a positive fraction of the target records. No deletion of all those records is justified by this calculation.

## 4. Checks

Run `python3 -B pool_check.py` here. [The script](pool_check.py) excludes a high-use part of a synthetic pool, four forbidden fields and field conflicts, including repeats. It moves [the earlier fixture](../bit-leading-length/six_check.py) to $s=8192$, $b=16$, $t=4$ using the 24 selected controls. Both proposals at every label and the wire order pass on 64 arrays. The four red and twenty single-role blue controls have the specified six-edge graphs. This checks the wiring at distinct scales. The asymptotic sizes in the greedy bound are sufficient conditions and are unnecessary for this small example.

[Pool.lean](Pool.lean) verifies the finite greedy selection given the bound on conflicts and proves the surplus calculation with explicit losses. From `lean/` under Lean 4.19.0 run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-aggregate-uses/Pool.lean`. `Aggregate.partition` reports `propext` and `Quot.sound`. `Aggregate.select` and `surplus` report `propext`, `Classical.choice` and `Quot.sound`. The slot counts, application to the family and inherited rectangle argument remain handwritten. These are author checks.
